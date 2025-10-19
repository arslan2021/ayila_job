from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate
import os
from dotenv import load_dotenv

from config import config
from models import db

# Load environment variables
load_dotenv()

def create_app(config_name='development'):
    """Application factory pattern"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    CORS(app, resources={
        r"/api/*": {
            "origins": ["http://localhost:8080", "http://127.0.0.1:8080"],
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"],
            "expose_headers": ["Content-Type", "Authorization"],
            "supports_credentials": True
        }
    })
    jwt = JWTManager(app)
    migrate = Migrate(app, db)
    
    # Create upload folder
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Initialize NLP service (happens in background after server starts)
    def init_nlp_in_background():
        """Initialize NLP service after server starts to avoid blocking"""
        with app.app_context():
            try:
                from api.resume import init_nlp_service
                print("🔄 Loading NLP model in background... (this takes 30-60 seconds)")
                init_nlp_service(app.config['SPACY_MODEL'])
                print("✓ NLP service initialized successfully!")
            except Exception as e:
                print(f"⚠ Warning: NLP service initialization failed: {e}")
                print("  Run: python -m spacy download en_core_web_sm")
    
    # Schedule NLP initialization in background (non-blocking)
    import threading
    nlp_thread = threading.Thread(target=init_nlp_in_background, daemon=True)
    nlp_thread.start()
    
    # Register blueprints
    from api.auth import auth_bp
    from api.resume import resume_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(resume_bp)
    
    # Health check endpoint
    @app.route('/api/health', methods=['GET'])
    def health_check():
        return jsonify({
            'status': 'healthy',
            'service': 'Resume Optimizer API',
            'version': '1.0.0'
        }), 200
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Endpoint not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return jsonify({'error': 'Internal server error'}), 500
    
    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        print(f"⚠ JWT Error: Token has expired - Header: {jwt_header}")
        return jsonify({'error': 'Token has expired'}), 401
    
    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        print(f"⚠ JWT Error: Invalid token - Error: {error}")
        return jsonify({'error': 'Invalid token', 'details': str(error)}), 401
    
    @jwt.unauthorized_loader
    def missing_token_callback(error):
        print(f"⚠ JWT Error: Authorization token is missing - Error: {error}")
        return jsonify({'error': 'Authorization token is missing'}), 401
    
    return app

if __name__ == '__main__':
    app = create_app(os.environ.get('FLASK_ENV', 'development'))
    
    # Create database tables
    with app.app_context():
        db.create_all()
        print("✓ Database tables created")
    
    # Run application
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '0.0.0.0')
    
    print(f"\n🚀 Resume Optimizer API starting on http://{host}:{port}")
    print(f"📝 Environment: {os.environ.get('FLASK_ENV', 'development')}")
    print(f"🔗 Frontend URL: {app.config['FRONTEND_URL']}\n")
    
    app.run(host=host, port=port, debug=True)
