# ResuGenious - Resume Optimizer Backend

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Installation

1. **Navigate to backend directory:**

```bash
cd backend
```

2. **Create virtual environment:**

```bash
python -m venv venv
```

3. **Activate virtual environment:**

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
venv\Scripts\activate.bat
```

**Linux/Mac:**

```bash
source venv/bin/activate
```

4. **Install dependencies:**

```bash
pip install -r requirements.txt
```

5. **Download spaCy language model:**

```bash
python -m spacy download en_core_web_sm
```

6. **Set up environment variables:**

```bash
cp .env.example .env
```

Edit `.env` file with your configuration.

7. **Initialize database:**

```bash
python app.py
```

The database tables will be created automatically on first run.

8. **Run the application:**

```bash
python app.py
```

The API will be available at `http://localhost:5000`

## 📚 API Documentation

### Authentication Endpoints

#### Register User

```http
POST /api/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123",
  "full_name": "John Doe"
}
```

#### Login

```http
POST /api/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}
```

#### Get Profile

```http
GET /api/auth/profile
Authorization: Bearer <token>
```

### Resume Endpoints

#### Upload Resume

```http
POST /api/resume/upload
Authorization: Bearer <token>
Content-Type: multipart/form-data

file: <resume.pdf or resume.docx>
```

#### Analyze Resume

```http
POST /api/resume/analyze
Authorization: Bearer <token>
Content-Type: application/json

{
  "resume_id": 1,
  "job_description": "Job posting text..."
}
```

#### List Resumes

```http
GET /api/resume/list
Authorization: Bearer <token>
```

#### Get Resume Details

```http
GET /api/resume/{resume_id}
Authorization: Bearer <token>
```

#### Delete Resume

```http
DELETE /api/resume/{resume_id}
Authorization: Bearer <token>
```

## 🏗️ Project Structure

```
backend/
├── app.py                  # Application entry point
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── api/
│   ├── auth.py            # Authentication routes
│   └── resume.py          # Resume management routes
├── models/
│   └── __init__.py        # Database models
├── services/
│   ├── resume_parser.py   # PDF/DOCX parsing service
│   └── nlp_analyzer.py    # NLP analysis service
├── utils/
│   └── file_handler.py    # File operations utility
└── uploads/               # Uploaded resumes storage
```

## 🧪 Testing

Run tests:

```bash
pytest
```

With coverage:

```bash
pytest --cov=. --cov-report=html
```

## 🐳 Docker Deployment

Build and run with Docker:

```bash
docker build -t resume-optimizer-backend .
docker run -p 5000:5000 resume-optimizer-backend
```

## 🔧 Configuration

Key environment variables:

- `FLASK_ENV`: development or production
- `SECRET_KEY`: Flask secret key
- `JWT_SECRET_KEY`: JWT token secret
- `DATABASE_URL`: Database connection string
- `UPLOAD_FOLDER`: Path for uploaded files
- `SPACY_MODEL`: spaCy model name (default: en_core_web_sm)
- `FRONTEND_URL`: Frontend URL for CORS

## 📊 Database Schema

### Users

- id (Primary Key)
- email (Unique)
- password_hash
- full_name
- created_at
- updated_at

### Resumes

- id (Primary Key)
- user_id (Foreign Key)
- filename
- original_filename
- file_path
- file_type (pdf/docx)
- file_size
- parsed_text
- uploaded_at

### OptimizationResults

- id (Primary Key)
- resume_id (Foreign Key)
- job_description
- ats_score
- keyword_matches (JSON)
- missing_keywords (JSON)
- suggestions (JSON)
- rephrasing_recommendations (JSON)
- skill_gaps (JSON)
- created_at
- optimized_resume_path

## 🔐 Security

- JWT-based authentication
- Password hashing with Werkzeug
- File upload validation
- CORS protection
- SQL injection prevention via SQLAlchemy ORM

## 📝 Development Notes

### Adding New Features

1. Create service in `services/`
2. Add API route in `api/`
3. Update models if needed in `models/`
4. Add tests in `tests/`
5. Update documentation

### Common Issues

**spaCy model not found:**

```bash
python -m spacy download en_core_web_sm
```

**Database locked error:**
Delete the .db file and restart the application.

**Port already in use:**
Change PORT in .env file or kill the process using port 5000.

## 🤝 Contributing

1. Fork the repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

## 📄 License

MIT License - See LICENSE file for details
