from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    """User model for authentication and profile management"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    resumes = db.relationship('Resume', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hash and set user password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check if provided password matches hash"""
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        """Convert user object to dictionary"""
        return {
            'id': self.id,
            'email': self.email,
            'full_name': self.full_name,
            'created_at': self.created_at.isoformat(),
            'resume_count': self.resumes.count()
        }

class Resume(db.Model):
    """Resume model for storing uploaded resumes and their metadata"""
    __tablename__ = 'resumes'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    filename = db.Column(db.String(255), nullable=False)
    original_filename = db.Column(db.String(255), nullable=False)
    file_path = db.Column(db.String(500), nullable=False)
    file_type = db.Column(db.String(10), nullable=False)  # pdf or docx
    file_size = db.Column(db.Integer)  # in bytes
    parsed_text = db.Column(db.Text)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    optimizations = db.relationship('OptimizationResult', backref='resume', lazy='dynamic', cascade='all, delete-orphan')
    
    def to_dict(self):
        """Convert resume object to dictionary"""
        return {
            'id': self.id,
            'filename': self.original_filename,
            'file_type': self.file_type,
            'file_size': self.file_size,
            'uploaded_at': self.uploaded_at.isoformat(),
            'optimization_count': self.optimizations.count()
        }

class OptimizationResult(db.Model):
    """Model for storing resume optimization analysis results"""
    __tablename__ = 'optimization_results'
    
    id = db.Column(db.Integer, primary_key=True)
    resume_id = db.Column(db.Integer, db.ForeignKey('resumes.id'), nullable=False, index=True)
    job_description = db.Column(db.Text, nullable=False)
    
    # Analysis Results
    ats_score = db.Column(db.Float)  # 0-100 score
    keyword_matches = db.Column(db.JSON)  # List of matched keywords
    missing_keywords = db.Column(db.JSON)  # List of missing keywords
    suggestions = db.Column(db.JSON)  # List of improvement suggestions
    rephrasing_recommendations = db.Column(db.JSON)  # Text improvements
    skill_gaps = db.Column(db.JSON)  # Missing skills analysis
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    optimized_resume_path = db.Column(db.String(500))  # Path to generated optimized resume
    
    def to_dict(self):
        """Convert optimization result to dictionary"""
        return {
            'id': self.id,
            'resume_id': self.resume_id,
            'ats_score': self.ats_score,
            'keyword_matches': self.keyword_matches or [],
            'missing_keywords': self.missing_keywords or [],
            'suggestions': self.suggestions or [],
            'rephrasing_recommendations': self.rephrasing_recommendations or [],
            'skill_gaps': self.skill_gaps or [],
            'created_at': self.created_at.isoformat(),
            'has_optimized_resume': bool(self.optimized_resume_path)
        }
