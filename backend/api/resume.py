from flask import Blueprint, request, jsonify, send_file
try:
    import importlib
    _jwt_mod = importlib.import_module('flask_jwt_extended')
    jwt_required = getattr(_jwt_mod, 'jwt_required')
    get_jwt_identity = getattr(_jwt_mod, 'get_jwt_identity')
except Exception:
    # Provide safe fallbacks for environments without flask_jwt_extended
    def jwt_required(optional=False):
        # Minimal decorator that does not enforce auth when the library is missing
        def _decorator(fn):
            def wrapper(*args, **kwargs):
                return fn(*args, **kwargs)
            wrapper.__name__ = getattr(fn, '__name__', 'wrapped')
            return wrapper
        return _decorator if isinstance(optional, bool) else _decorator

    def get_jwt_identity():
        # Log a warning once to make missing dependency visible, then return None
        try:
            # Avoid repeated noisy logs
            if not hasattr(get_jwt_identity, '_warned'):
                print('⚠️ flask_jwt_extended is not installed; JWT protection is disabled in this environment.')
                setattr(get_jwt_identity, '_warned', True)
        except Exception:
            pass
        return None
from werkzeug.utils import secure_filename
import os
from datetime import datetime

from models import db, User, Resume, OptimizationResult
from services.resume_parser import ResumeParserService
from services.nlp_analyzer import NLPAnalyzerService
from services.resume_generator import ResumeGenerator
from utils.file_handler import FileHandler
from config import Config

# Create blueprint
resume_bp = Blueprint('resume', __name__, url_prefix='/api/resume')

# Initialize services
parser_service = ResumeParserService()
resume_generator = ResumeGenerator()
nlp_service = None  # Will be initialized in app.py
file_handler = FileHandler()

def init_nlp_service(model_name):
    """Initialize NLP service with spaCy model"""
    global nlp_service
    nlp_service = NLPAnalyzerService(model_name)

@resume_bp.route('/test', methods=['GET', 'POST', 'OPTIONS'])
def test_endpoint():
    """Test endpoint for CORS verification"""
    if request.method == 'OPTIONS':
        return '', 200
    return jsonify({'message': 'CORS test successful', 'method': request.method}), 200

@resume_bp.route('/upload', methods=['POST', 'OPTIONS'])
@jwt_required(optional=True)
def upload_resume():
    """
    Upload and parse a resume file
    
    Expected form data:
    - file: Resume file (PDF or DOCX)
    """
    # Handle OPTIONS preflight request
    if request.method == 'OPTIONS':
        return '', 200
        
    try:
        # Debug: Log authorization header
        auth_header = request.headers.get('Authorization', 'No Authorization header')
        print(f"📋 Authorization header: {auth_header[:50]}...")
        
        # Verify JWT token for actual request
        user_identity = get_jwt_identity()
        if not user_identity:
            return jsonify({'error': 'Authentication required'}), 401
            
        user_id = int(user_identity)  # Convert back to int
        print(f"✓ Upload request authenticated for user_id: {user_id}")
        
        # Debug: Check what's in the request
        print(f"📦 Request files: {list(request.files.keys())}")
        print(f"📦 Request form: {list(request.form.keys())}")
        print(f"📦 Content-Type: {request.content_type}")
        
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Validate file type
        if not file_handler.allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Only PDF and DOCX are allowed'}), 400
        
        # Save file
        file_info = file_handler.save_file(file, user_id)
        
        # Parse resume
        parse_result = parser_service.parse_resume(file_info['file_path'], file_info['file_type'])
        
        if not parse_result['success']:
            file_handler.delete_file(file_info['file_path'])
            return jsonify({'error': parse_result['error']}), 400
        
        # Validate content
        validation = parser_service.validate_resume_content(parse_result['text'])
        
        # Save to database
        resume = Resume(
            user_id=user_id,
            filename=file_info['filename'],
            original_filename=file_info['original_filename'],
            file_path=file_info['file_path'],
            file_type=file_info['file_type'],
            file_size=file_info['file_size'],
            parsed_text=parse_result['text']
        )
        
        db.session.add(resume)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Resume uploaded and parsed successfully',
            'resume': resume.to_dict(),
            'validation': validation,
            'preview': parse_result['text'][:500] + '...' if len(parse_result['text']) > 500 else parse_result['text']
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Upload failed: {str(e)}'}), 500

@resume_bp.route('/analyze', methods=['POST', 'OPTIONS'])
@jwt_required(optional=True)
def analyze_resume():
    """
    Analyze resume against job description
    
    Expected JSON:
    - resume_id: ID of uploaded resume
    - job_description: Target job posting text
    """
    # Handle OPTIONS preflight request
    if request.method == 'OPTIONS':
        return '', 200
        
    try:
        # Verify JWT token for actual request
        user_identity = get_jwt_identity()
        if not user_identity:
            return jsonify({'error': 'Authentication required'}), 401
            
        user_id = int(user_identity)  # Convert back to int
        data = request.get_json()
        
        if not data or 'resume_id' not in data or 'job_description' not in data:
            return jsonify({'error': 'Missing required fields'}), 400
        
        resume_id = data['resume_id']
        job_description = data['job_description']
        
        # Validate job description
        if len(job_description.strip()) < 50:
            return jsonify({'error': 'Job description is too short'}), 400
        
        # Get resume
        resume = Resume.query.filter_by(id=resume_id, user_id=user_id).first()
        if not resume:
            return jsonify({'error': 'Resume not found'}), 404
        
        # Perform NLP analysis
        if not nlp_service:
            return jsonify({'error': 'NLP service not initialized'}), 500
        
        analysis = nlp_service.analyze_resume_vs_job(resume.parsed_text, job_description)
        
        # Save optimization result
        optimization = OptimizationResult(
            resume_id=resume_id,
            job_description=job_description,
            ats_score=analysis['ats_score'],
            keyword_matches=analysis['keyword_matches'],
            missing_keywords=analysis['missing_keywords'],
            suggestions=analysis['suggestions'],
            rephrasing_recommendations=analysis['rephrasing_recommendations'],
            skill_gaps=analysis['missing_skills']
        )
        
        db.session.add(optimization)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Analysis completed successfully',
            'optimization_id': optimization.id,
            'analysis': optimization.to_dict(),
            'statistics': analysis['statistics']
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500

@resume_bp.route('/list', methods=['GET'])
@jwt_required()
def list_resumes():
    """Get all resumes for current user"""
    try:
        user_id = int(get_jwt_identity())  # Convert back to int
        resumes = Resume.query.filter_by(user_id=user_id).order_by(Resume.uploaded_at.desc()).all()
        
        return jsonify({
            'success': True,
            'resumes': [resume.to_dict() for resume in resumes],
            'count': len(resumes)
        }), 200
    
    except Exception as e:
        return jsonify({'error': f'Failed to fetch resumes: {str(e)}'}), 500

@resume_bp.route('/<int:resume_id>', methods=['GET'])
@jwt_required()
def get_resume(resume_id):
    """Get specific resume details"""
    try:
        user_id = int(get_jwt_identity())  # Convert back to int
        resume = Resume.query.filter_by(id=resume_id, user_id=user_id).first()
        
        if not resume:
            return jsonify({'error': 'Resume not found'}), 404
        
        # Get all optimizations for this resume
        optimizations = OptimizationResult.query.filter_by(resume_id=resume_id).order_by(
            OptimizationResult.created_at.desc()
        ).all()
        
        return jsonify({
            'success': True,
            'resume': resume.to_dict(),
            'optimizations': [opt.to_dict() for opt in optimizations]
        }), 200
    
    except Exception as e:
        return jsonify({'error': f'Failed to fetch resume: {str(e)}'}), 500

@resume_bp.route('/<int:resume_id>', methods=['DELETE'])
@jwt_required()
def delete_resume(resume_id):
    """Delete a resume and its optimizations"""
    try:
        user_id = int(get_jwt_identity())  # Convert back to int
        resume = Resume.query.filter_by(id=resume_id, user_id=user_id).first()
        
        if not resume:
            return jsonify({'error': 'Resume not found'}), 404
        
        # Delete file
        file_handler.delete_file(resume.file_path)
        
        # Delete from database (cascades to optimizations)
        db.session.delete(resume)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Resume deleted successfully'
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Failed to delete resume: {str(e)}'}), 500

@resume_bp.route('/optimization/<int:optimization_id>', methods=['GET'])
@jwt_required()
def get_optimization(optimization_id):
    """Get specific optimization result"""
    try:
        user_id = int(get_jwt_identity())  # Convert back to int
        
        optimization = OptimizationResult.query.join(Resume).filter(
            OptimizationResult.id == optimization_id,
            Resume.user_id == user_id
        ).first()
        
        if not optimization:
            return jsonify({'error': 'Optimization not found'}), 404
        
        return jsonify({
            'success': True,
            'optimization': optimization.to_dict()
        }), 200
    
    except Exception as e:
        return jsonify({'error': f'Failed to fetch optimization: {str(e)}'}), 500

@resume_bp.route('/generate', methods=['POST', 'OPTIONS'])
@jwt_required(optional=True)
def generate_optimized_resume():
    """
    Generate an optimized resume based on analysis results
    
    Expected JSON:
    - resume_id: ID of uploaded resume
    - job_description: Target job posting text
    - include_recommendations: Whether to include AI recommendations section
    """
    # Handle OPTIONS preflight request
    if request.method == 'OPTIONS':
        return '', 200
        
    try:
        # Verify JWT token for actual request
        user_identity = get_jwt_identity()
        if not user_identity:
            return jsonify({'error': 'Authentication required'}), 401
            
        user_id = int(user_identity)
        data = request.get_json()
        
        if not data or 'resume_id' not in data or 'job_description' not in data:
            return jsonify({'error': 'Missing required fields'}), 400
        
        resume_id = data['resume_id']
        job_description = data['job_description']
        include_recommendations = data.get('include_recommendations', True)
        
        # Validate job description
        if len(job_description.strip()) < 50:
            return jsonify({'error': 'Job description is too short'}), 400
        
        # Get resume
        resume = Resume.query.filter_by(id=resume_id, user_id=user_id).first()
        if not resume:
            return jsonify({'error': 'Resume not found'}), 404
        
        # Perform analysis if not already done
        if not nlp_service:
            return jsonify({'error': 'NLP service not initialized'}), 500
        
        analysis_results = nlp_service.analyze_resume_vs_job(resume.parsed_text, job_description)
        
        # Parse the original resume content
        import json
        print(f"🔍 DEBUG: resume.parsed_text type: {type(resume.parsed_text)}")
        print(f"🔍 DEBUG: resume.parsed_text content: {resume.parsed_text[:200]}...")
        
        try:
            parsed_content = json.loads(resume.parsed_text) if isinstance(resume.parsed_text, str) else resume.parsed_text
            print(f"🔍 DEBUG: parsed_content type: {type(parsed_content)}")
            print(f"🔍 DEBUG: parsed_content keys: {list(parsed_content.keys()) if isinstance(parsed_content, dict) else 'Not a dict'}")
        except (json.JSONDecodeError, TypeError) as e:
            print(f"🔍 DEBUG: JSON parsing failed: {e}")
            # Fallback: create basic structure from text
            parsed_content = {
                'name': 'Professional Resume',
                'summary': resume.parsed_text[:500] if resume.parsed_text else '',
                'skills': [],
                'experience': [],
                'education': []
            }
            print(f"🔍 DEBUG: Using fallback parsed_content")
        
        print(f"🔍 DEBUG: analysis_results type: {type(analysis_results)}")
        print(f"🔍 DEBUG: analysis_results keys: {list(analysis_results.keys()) if isinstance(analysis_results, dict) else 'Not a dict'}")
        
        # Generate the optimized resume
        pdf_path = resume_generator.generate_optimized_resume(
            parsed_resume=parsed_content,
            job_description=job_description,
            analysis_results=analysis_results,
            user_id=user_id
        )
        
        # Save generation record
        optimization = OptimizationResult(
            resume_id=resume_id,
            job_description=job_description,
            ats_score=analysis_results['ats_score'],
            keyword_matches=analysis_results['keyword_matches'],
            missing_keywords=analysis_results['missing_keywords'],
            suggestions=analysis_results['suggestions'],
            rephrasing_recommendations=analysis_results['rephrasing_recommendations'],
            skill_gaps=analysis_results['missing_skills']
        )
        
        db.session.add(optimization)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Optimized resume generated successfully',
            'analysis': analysis_results,
            'download_url': f'/api/resume/download/{os.path.basename(pdf_path)}',
            'filename': os.path.basename(pdf_path)
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Failed to generate resume: {str(e)}'}), 500

@resume_bp.route('/download/<filename>', methods=['GET'])
@jwt_required()
def download_generated_resume(filename):
    """Download generated resume file"""
    try:
        user_id = int(get_jwt_identity())
        
        # Security: Ensure file belongs to user (check filename prefix or user id)
        # The generator may produce files with different prefixes (suggested_resume_...)
        allowed_prefixes = [f'optimized_resume_{user_id}_', f'suggested_resume_{user_id}_']
        if not any(filename.startswith(p) for p in allowed_prefixes):
            # As a fallback, allow filenames that contain the user id segment
            if f'_{user_id}_' not in filename:
                return jsonify({'error': 'Unauthorized file access'}), 403

        # Sanitize filename and build path
        safe_name = secure_filename(filename)
        file_path = os.path.join("uploads", "generated", safe_name)
        
        if not os.path.exists(file_path):
            return jsonify({'error': 'File not found'}), 404
        
        return send_file(
            file_path,
            as_attachment=True,
            download_name=filename,
            mimetype='application/pdf'
        )
    
    except Exception as e:
        return jsonify({'error': f'Failed to download file: {str(e)}'}), 500
