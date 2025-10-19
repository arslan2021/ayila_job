# ResuGenious Builder - Complete Setup Guide

## 📋 Project Overview

**ResuGenious** is an AI-powered Resume Optimizer that helps fresh graduates create ATS-friendly resumes. The application analyzes resumes against job descriptions using NLP to provide keyword optimization, content suggestions, and ATS compatibility scoring.

### Technology Stack

**Backend:**

- Python 3.10 with Flask
- SQLAlchemy (SQLite database)
- spaCy for NLP analysis
- PyPDF2 & python-docx for document parsing
- Flask-JWT-Extended for authentication

**Frontend:**

- React 18 with TypeScript
- Vite build tool
- Tailwind CSS with shadcn/ui components
- Axios for API communication
- React Router for navigation

---

## 🚀 Complete Setup Instructions

### Part 1: Backend Setup

#### Step 1: Navigate to Backend Directory

```powershell
cd backend
```

#### Step 2: Create Python Virtual Environment

```powershell
python -m venv venv
```

#### Step 3: Activate Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

If you get a PowerShell execution policy error, run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### Step 4: Install Python Dependencies

```powershell
pip install -r requirements.txt
```

This will install:

- Flask and extensions (CORS, JWT, SQLAlchemy, Migrate)
- Document processors (PyPDF2, python-docx, pdfkit)
- NLP libraries (spaCy, transformers, nltk)
- Utilities and testing tools

#### Step 5: Download spaCy Language Model

```powershell
python -m spacy download en_core_web_sm
```

#### Step 6: Configure Environment Variables

```powershell
copy .env.example .env
```

Edit the `.env` file with your settings:

```env
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here
DATABASE_URL=sqlite:///resume_optimizer.db
FRONTEND_URL=http://localhost:8080
```

#### Step 7: Initialize Database and Run Backend

```powershell
python app.py
```

The backend will:

- Create database tables automatically
- Initialize NLP service
- Start on `http://localhost:5000`

You should see:

```
✓ Database tables created
✓ NLP service initialized with model: en_core_web_sm
🚀 Resume Optimizer API starting on http://0.0.0.0:5000
```

---

### Part 2: Frontend Setup

#### Step 1: Open New Terminal (Keep Backend Running)

Open a new PowerShell window in the project root directory.

#### Step 2: Install Frontend Dependencies

```powershell
npm install
```

This will install all React, TypeScript, and UI dependencies including axios.

#### Step 3: Configure Environment Variables

```powershell
copy .env.example .env
```

Edit the `.env` file:

```env
VITE_API_URL=http://localhost:5000/api
```

#### Step 4: Start Development Server

```powershell
npm run dev
```

The frontend will start on `http://localhost:8080`

---

## 🧪 Testing the Application

### 1. Test Backend Health

Open browser or use curl:

```
http://localhost:5000/api/health
```

Expected response:

```json
{
  "status": "healthy",
  "service": "Resume Optimizer API",
  "version": "1.0.0"
}
```

### 2. Test User Registration

Use the frontend at `http://localhost:8080/auth` or use curl:

```powershell
curl -X POST http://localhost:5000/api/auth/register `
  -H "Content-Type: application/json" `
  -d '{\"email\":\"test@example.com\",\"password\":\"test123\",\"full_name\":\"Test User\"}'
```

### 3. Test Resume Upload

1. Register/Login through the frontend
2. Navigate to home page
3. Upload a PDF or DOCX resume
4. Paste a job description
5. Click "Analyze Resume"

---

## 📁 Project Structure

```
resu-genious-builder/
├── backend/                    # Python Flask Backend
│   ├── api/                   # API endpoints
│   │   ├── auth.py           # Authentication routes
│   │   └── resume.py         # Resume management routes
│   ├── models/               # Database models
│   │   └── __init__.py       # User, Resume, OptimizationResult
│   ├── services/             # Business logic
│   │   ├── resume_parser.py  # PDF/DOCX parsing
│   │   └── nlp_analyzer.py   # NLP analysis
│   ├── utils/                # Utilities
│   │   └── file_handler.py   # File operations
│   ├── uploads/              # Uploaded resumes
│   ├── app.py                # Application entry point
│   ├── config.py             # Configuration
│   ├── requirements.txt      # Python dependencies
│   └── .env                  # Environment variables
│
├── src/                       # React Frontend
│   ├── components/           # React components
│   │   ├── Header.tsx
│   │   └── ui/              # shadcn/ui components
│   ├── contexts/            # React contexts
│   │   └── AuthContext.tsx  # Authentication state
│   ├── pages/               # Page components
│   │   ├── Home.tsx
│   │   ├── About.tsx
│   │   ├── Contact.tsx
│   │   ├── Auth.tsx
│   │   └── NotFound.tsx
│   ├── lib/                 # Utilities
│   │   ├── api.ts          # API client
│   │   └── utils.ts
│   ├── App.tsx              # Main app component
│   └── main.tsx             # Entry point
│
├── docker-compose.yml         # Docker orchestration
├── package.json              # Node dependencies
├── vite.config.ts            # Vite configuration
├── tailwind.config.ts        # Tailwind configuration
└── README.md                 # Project documentation
```

---

## 🔑 Key Features Implemented

### Backend Features:

✅ **User Authentication**

- JWT-based authentication
- Secure password hashing
- User registration and login

✅ **Resume Management**

- PDF and DOCX parsing
- File upload with validation
- Resume storage and retrieval

✅ **NLP Analysis**

- Keyword extraction using spaCy
- ATS score calculation (0-100)
- Skill gap analysis
- Content quality recommendations

✅ **Optimization Engine**

- Job description analysis
- Keyword matching
- Missing skills detection
- Actionable suggestions

### Frontend Features:

✅ **Modern UI**

- Responsive design with Tailwind CSS
- shadcn/ui component library
- Dark/light mode support

✅ **User Authentication**

- Sign up and login forms
- Protected routes
- JWT token management

✅ **Resume Upload**

- Drag-and-drop interface
- File type validation
- Upload progress tracking

✅ **Analysis Dashboard**

- ATS score visualization
- Keyword recommendations
- Skill gap insights
- Rephrasing suggestions

---

## 🔧 API Endpoints

### Authentication

```
POST /api/auth/register     - Register new user
POST /api/auth/login        - Login user
GET  /api/auth/profile      - Get user profile
PUT  /api/auth/profile      - Update profile
GET  /api/auth/verify       - Verify JWT token
```

### Resume Management

```
POST   /api/resume/upload                  - Upload resume
POST   /api/resume/analyze                 - Analyze vs job description
GET    /api/resume/list                    - List all user resumes
GET    /api/resume/{id}                    - Get resume details
DELETE /api/resume/{id}                    - Delete resume
GET    /api/resume/optimization/{id}       - Get optimization result
```

---

## 🐳 Docker Deployment

### Build and Run with Docker Compose:

```powershell
docker-compose up --build
```

This starts both frontend and backend services.

### Access Application:

- Frontend: `http://localhost:8080`
- Backend: `http://localhost:5000`

---

## 🔐 Security Features

- ✅ JWT authentication with token expiration
- ✅ Password hashing (Werkzeug)
- ✅ CORS protection
- ✅ File type validation
- ✅ SQL injection prevention (SQLAlchemy ORM)
- ✅ Secure file upload handling

---

## 📊 Database Schema

### Users Table

```sql
id              INTEGER PRIMARY KEY
email           VARCHAR(120) UNIQUE NOT NULL
password_hash   VARCHAR(255) NOT NULL
full_name       VARCHAR(100) NOT NULL
created_at      DATETIME
updated_at      DATETIME
```

### Resumes Table

```sql
id                  INTEGER PRIMARY KEY
user_id             INTEGER FOREIGN KEY
filename            VARCHAR(255)
original_filename   VARCHAR(255)
file_path           VARCHAR(500)
file_type           VARCHAR(10)
file_size           INTEGER
parsed_text         TEXT
uploaded_at         DATETIME
```

### OptimizationResults Table

```sql
id                          INTEGER PRIMARY KEY
resume_id                   INTEGER FOREIGN KEY
job_description             TEXT
ats_score                   FLOAT
keyword_matches             JSON
missing_keywords            JSON
suggestions                 JSON
rephrasing_recommendations  JSON
skill_gaps                  JSON
created_at                  DATETIME
optimized_resume_path       VARCHAR(500)
```

---

## 🚧 Next Steps (Roadmap)

### Phase 1: MVP Enhancements

- [ ] PDF export functionality for optimized resumes
- [ ] Resume template selection
- [ ] Email verification
- [ ] Password reset functionality

### Phase 2: Advanced Features

- [ ] Resume version history
- [ ] Multiple resume management
- [ ] LinkedIn profile import
- [ ] Cover letter generation

### Phase 3: AI Improvements

- [ ] Integrate Hugging Face transformers
- [ ] Advanced text rephrasing
- [ ] Industry-specific optimization
- [ ] Interview question prediction

### Phase 4: Monetization

- [ ] Free tier (2 resumes/month)
- [ ] Premium subscription
- [ ] University partnerships
- [ ] Job board integration

---

## ⚠️ Common Issues & Solutions

### Issue: spaCy model not found

**Solution:**

```powershell
python -m spacy download en_core_web_sm
```

### Issue: Port already in use

**Solution:**

```powershell
# Kill process on port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Issue: Database locked

**Solution:**
Delete `backend/resume_optimizer.db` and restart

### Issue: CORS errors

**Solution:**
Check `FRONTEND_URL` in backend `.env` matches frontend URL

### Issue: Module not found errors

**Solution:**

```powershell
# Backend
pip install -r requirements.txt

# Frontend
npm install
```

---

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [spaCy Documentation](https://spacy.io/)
- [React Documentation](https://react.dev/)
- [shadcn/ui Components](https://ui.shadcn.com/)
- [Tailwind CSS](https://tailwindcss.com/)

---

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👥 Support

For issues or questions:

- Create an issue on GitHub
- Email: support@resugenious.com
- Documentation: [Link to docs]

---
