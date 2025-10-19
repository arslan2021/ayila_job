# ResuGenious System Architecture Documentation

## 📊 Data Storage - Where Your Data Lives

### Database Structure

ResuGenious uses **SQLite database** for storing all user and resume data. The database file is located at:

```
backend/instance/resugenious.db
```

### Database Tables & Models

#### 1. **Users Table** (`users`)

Stores all sign-up and sign-in information:

- `id` - Unique user identifier (Primary Key)
- `email` - User's email address (Unique, Indexed)
- `password_hash` - Encrypted password (using Werkzeug's password hashing)
- `full_name` - User's full name
- `created_at` - Account creation timestamp
- `updated_at` - Last profile update timestamp

**Security**: Passwords are NEVER stored in plain text. They are hashed using `generate_password_hash()` from Werkzeug, which uses PBKDF2 with salt for secure password storage.

**Location in code**: `backend/models/__init__.py` - `User` class

#### 2. **Resumes Table** (`resumes`)

Stores uploaded resume files and metadata:

- `id` - Unique resume identifier
- `user_id` - Links to the user who uploaded (Foreign Key)
- `filename` - System-generated unique filename
- `original_filename` - Original file name from upload
- `file_path` - Physical location of the uploaded file
- `file_type` - File extension (pdf or docx)
- `file_size` - File size in bytes
- `parsed_text` - Extracted text content from the resume
- `upload_date` - When the resume was uploaded
- `last_analyzed` - Last analysis timestamp

**File Storage**: Physical files are stored in:

```
backend/uploads/
```

**Location in code**: `backend/models/__init__.py` - `Resume` class

#### 3. **Optimization Results Table** (`optimization_results`)

Stores NLP analysis results:

- `id` - Unique result identifier
- `resume_id` - Links to the analyzed resume (Foreign Key)
- `job_description` - The job description text used for analysis
- `ats_score` - ATS compatibility score (0-100)
- `keyword_matches` - JSON array of matched keywords
- `missing_keywords` - JSON array of keywords to add
- `skill_matches` - JSON array of matched skills
- `missing_skills` - JSON array of skills to add
- `suggestions` - JSON array of improvement suggestions
- `analysis_date` - When the analysis was performed

**Location in code**: `backend/models/__init__.py` - `OptimizationResult` class

---

## 🧠 NLP (Natural Language Processing) - How It Works

### Overview

ResuGenious uses **spaCy**, a powerful NLP library, to analyze resumes and job descriptions. The NLP engine compares your resume against job requirements to provide an ATS (Applicant Tracking System) score and actionable recommendations.

### NLP Components

#### 1. **spaCy Model**

- **Model Used**: `en_core_web_sm` (English Core Web Small)
- **Version**: 3.7.2
- **Capabilities**:
  - Part-of-Speech (POS) tagging
  - Named Entity Recognition (NER)
  - Dependency parsing
  - Word vectors for semantic similarity

**Loading**: The model is loaded in the background when the Flask server starts to avoid blocking the application startup (takes ~30-60 seconds).

#### 2. **Analysis Pipeline**

When you click "Analyze Resume vs Job", here's what happens:

##### Step 1: Text Preprocessing

```python
resume_doc = self.nlp(resume_text.lower())
job_doc = self.nlp(job_description.lower())
```

- Converts text to lowercase for consistency
- Tokenizes the text into words and sentences
- Performs linguistic analysis (POS tagging, NER, etc.)

##### Step 2: Keyword Extraction

```python
def _extract_keywords(self, doc):
    keywords = set()
    for token in doc:
        # Filter for meaningful words
        if (token.is_alpha and
            not token.is_stop and
            len(token.text) > 2 and
            token.pos_ in ['NOUN', 'PROPN', 'ADJ', 'VERB']):
            keywords.add(token.lemma_)

    # Add named entities (companies, technologies, etc.)
    for ent in doc.ents:
        if ent.label_ in ['ORG', 'PRODUCT', 'SKILL', 'GPE']:
            keywords.add(ent.text.lower())

    return keywords
```

**What it does**:

- Extracts nouns, proper nouns, adjectives, and verbs
- Removes common stop words (the, is, at, etc.)
- Identifies named entities (company names, technologies)
- Uses lemmatization (e.g., "running" → "run")

##### Step 3: Skills Detection

```python
def _extract_skills(self, text):
    # Database of 60+ technical and professional skills
    SKILLS_DATABASE = {
        'python', 'java', 'javascript', 'react', 'node.js',
        'sql', 'aws', 'docker', 'kubernetes', 'git',
        'leadership', 'communication', 'project management',
        # ... 50+ more skills
    }

    text_lower = text.lower()
    found_skills = set()
    for skill in SKILLS_DATABASE:
        if skill in text_lower:
            found_skills.add(skill)
    return found_skills
```

**What it does**:

- Scans for 60+ predefined technical and soft skills
- Case-insensitive matching
- Returns skills found in both resume and job description

##### Step 4: ATS Score Calculation

```python
def _calculate_ats_score(self, resume_keywords, job_keywords,
                         resume_skills, job_skills,
                         resume_text, job_text):
    # Keyword Match Score (40% weight)
    keyword_score = (len(keyword_matches) / len(job_keywords)) * 100 if job_keywords else 0

    # Skills Match Score (30% weight)
    skill_score = (len(skill_matches) / len(job_skills)) * 100 if job_skills else 0

    # Resume Length Score (10% weight)
    word_count = len(resume_text.split())
    length_score = self._score_resume_length(word_count)

    # Format/Structure Score (20% weight)
    format_score = self._score_resume_format(resume_text)

    # Weighted Average
    ats_score = (
        keyword_score * 0.40 +
        skill_score * 0.30 +
        length_score * 0.10 +
        format_score * 0.20
    )

    return min(100, max(0, ats_score))
```

**Score Breakdown**:

- **40%** - Keyword matching (how many job keywords are in your resume)
- **30%** - Skills matching (technical & soft skills overlap)
- **10%** - Resume length (optimal: 400-800 words)
- **20%** - Format quality (sections, bullet points, structure)

##### Step 5: Suggestions Generation

```python
def _generate_suggestions(self, missing_keywords, missing_skills, ats_score):
    suggestions = []

    # Critical suggestions (ATS < 40)
    if ats_score < 40:
        suggestions.append({
            'priority': 'high',
            'category': 'keywords',
            'suggestion': 'Add key job requirements to your resume'
        })

    # Skills suggestions
    if missing_skills:
        suggestions.append({
            'priority': 'high',
            'category': 'skills',
            'suggestion': f'Add missing skills: {", ".join(list(missing_skills)[:5])}'
        })

    # Format suggestions
    if not self._has_sections(resume_text):
        suggestions.append({
            'priority': 'medium',
            'category': 'format',
            'suggestion': 'Add clear sections (Experience, Education, Skills)'
        })

    return suggestions
```

**Suggestion Types**:

- **High Priority**: Critical keywords and skills missing
- **Medium Priority**: Format improvements, section additions
- **Low Priority**: Minor optimizations and enhancements

---

## 🔄 Complete Workflow

### User Registration & Login Flow

```
1. User fills sign-up form (email, password, full name)
   ↓
2. Frontend sends POST request to /api/auth/register
   ↓
3. Backend hashes password using Werkzeug
   ↓
4. User record saved to SQLite database (users table)
   ↓
5. JWT token generated and returned to frontend
   ↓
6. Token stored in browser's localStorage
   ↓
7. User redirected to /upload page
```

### Resume Analysis Flow

```
1. User selects PDF/DOCX file
   ↓
2. File uploaded to backend (/api/resume/upload)
   ↓
3. Backend parses file using PyPDF2 (PDF) or python-docx (DOCX)
   ↓
4. Extracted text saved to database (resumes table)
   ↓
5. Physical file saved to backend/uploads/
   ↓
6. Resume ID returned to frontend
   ↓
7. User pastes job description and clicks "Analyze"
   ↓
8. Frontend sends resume_id + job_description to /api/resume/analyze
   ↓
9. Backend loads spaCy NLP model
   ↓
10. NLP analysis performed (keyword extraction, skills matching, scoring)
    ↓
11. Analysis results saved to database (optimization_results table)
    ↓
12. Results returned to frontend with ATS score and suggestions
    ↓
13. User sees ATS score and recommendations
```

---

## 🔐 Security Features

### Password Security

- **Hashing Algorithm**: PBKDF2 with SHA-256
- **Salt**: Automatic random salt per password
- **Iterations**: 260,000+ iterations (Werkzeug default)
- **No Plain Text**: Passwords never stored or logged in plain text

### Authentication

- **JWT Tokens**: JSON Web Tokens for stateless authentication
- **Token Storage**: localStorage in browser
- **Token Expiration**: Configurable (default: 24 hours)
- **Protected Routes**: ProtectedRoute wrapper ensures authentication

### File Upload Security

- **File Type Validation**: Only PDF and DOCX allowed
- **File Size Limits**: Configurable max size
- **Sanitized Filenames**: System generates unique, safe filenames
- **User Isolation**: Users can only access their own resumes

---

## 📁 File Structure

```
backend/
├── instance/
│   └── resugenious.db          # SQLite database (auto-created)
├── uploads/                     # Uploaded resume files
│   └── [user files here]
├── api/
│   ├── auth.py                 # Authentication endpoints
│   └── resume.py               # Resume upload/analysis endpoints
├── models/
│   └── __init__.py             # Database models (User, Resume, OptimizationResult)
├── services/
│   ├── nlp_analyzer.py         # NLP analysis engine (spaCy)
│   └── resume_parser.py        # PDF/DOCX parsing
└── app.py                      # Flask application entry point

frontend/
├── src/
│   ├── contexts/
│   │   └── AuthContext.tsx    # Authentication state management
│   ├── pages/
│   │   ├── Auth.tsx           # Sign-up/Sign-in page
│   │   └── Upload.tsx         # Resume upload & analysis
│   └── lib/
│       └── api.ts             # API client (axios)
```

---

## 🚀 Technologies Used

### Backend

- **Flask 3.0.0** - Python web framework
- **SQLAlchemy 2.0.23** - ORM for database
- **spaCy 3.7.2** - NLP library
- **PyPDF2 3.0.1** - PDF parsing
- **python-docx 1.1.0** - DOCX parsing
- **Flask-JWT-Extended** - JWT authentication
- **Werkzeug** - Password hashing

### Frontend

- **React 18.3.1** - UI framework
- **TypeScript** - Type safety
- **axios 1.6.2** - HTTP client
- **Tailwind CSS** - Styling
- **shadcn/ui** - Component library

### Database

- **SQLite** - Lightweight, file-based database
- **Flask-Migrate** - Database migrations

---

## 💡 Key Insights

### Why SQLite?

- **No Setup Required**: Database file auto-created on first run
- **Perfect for MVP**: Simple, fast, and reliable
- **Easy Backup**: Just copy the .db file
- **Portable**: Works on any OS without installation

### Why spaCy?

- **Production Ready**: Used by major companies
- **Fast**: Optimized in Cython
- **Accurate**: State-of-the-art NLP models
- **Extensive**: Built-in POS tagging, NER, and more

### Why JWT?

- **Stateless**: No server-side session storage needed
- **Scalable**: Works across multiple servers
- **Secure**: Signed tokens prevent tampering
- **Standard**: Industry-standard authentication

---

## 🎯 Next Steps

To see everything in action:

1. **Start Backend Server**:

   ```powershell
   cd backend
   .\start.ps1
   ```

2. **Start Frontend Server**:

   ```powershell
   cd ..
   npm run dev
   ```

3. **Test the Flow**:
   - Go to http://localhost:8080
   - Sign up with a new account
   - Upload a resume (PDF/DOCX)
   - Paste a job description
   - Click "Analyze Resume vs Job"
   - See your ATS score and recommendations!

---

**Last Updated**: October 19, 2025
**Version**: 1.0
**Author**: ResuGenious by TechSnip
