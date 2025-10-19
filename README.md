# ResuGenious - AI-Powered Resume Optimizer

![ResuGenious](https://img.shields.io/badge/Status-MVP-green) ![Python](https://img.shields.io/badge/Python-3.10-blue) ![React](https://img.shields.io/badge/React-18-blue) ![License](https://img.shields.io/badge/License-MIT-yellow)

**ResuGenious** is an AI-powered web application that helps fresh graduates create ATS-friendly resumes. Upload your resume, paste a job description, and get instant optimization suggestions powered by natural language processing.

## 🎯 Problem Statement

Fresh graduates struggle to create effective resumes that pass Applicant Tracking Systems (ATS) and impress employers. ResuGenious solves this by:

- ✅ Analyzing resumes against job descriptions
- ✅ Providing keyword optimization suggestions
- ✅ Calculating ATS compatibility scores
- ✅ Offering content improvement recommendations
- ✅ Identifying skill gaps

## 🚀 Quick Start

### Prerequisites

- Python 3.10+ (for backend)
- Node.js 18+ (for frontend)
- npm or bun package manager

### Option 1: Automated Setup (Recommended)

#### Backend:

```powershell
cd backend
.\start.ps1
```

#### Frontend (new terminal):

```powershell
npm install
npm run dev
```

### Option 2: Manual Setup

See [PROJECT_SETUP.md](PROJECT_SETUP.md) for detailed step-by-step instructions.

### Option 3: Docker

```powershell
docker-compose up --build
```

## 📋 Features

### ✨ Core Features (MVP)

- **Resume Upload & Parsing**: Support for PDF and DOCX formats
- **Job Description Analysis**: AI-powered keyword extraction
- **ATS Score**: 0-100 compatibility rating
- **Optimization Suggestions**:
  - Keyword recommendations
  - Missing skills detection
  - Content rephrasing suggestions
  - Action verb improvements
- **User Dashboard**: Save multiple resumes and view analysis history
- **Secure Authentication**: JWT-based user accounts

### 🎨 UI Features

- Modern, responsive design with Tailwind CSS
- 48+ shadcn/ui components
- Dark/light mode support
- Drag-and-drop file upload
- Real-time analysis feedback

## 🛠 Technology Stack

### Backend

- **Framework**: Flask 3.0
- **Database**: SQLite (SQLAlchemy ORM)
- **NLP**: spaCy, NLTK
- **Document Processing**: PyPDF2, python-docx
- **Authentication**: Flask-JWT-Extended
- **API**: RESTful with CORS support

### Frontend

- **Framework**: React 18 with TypeScript
- **Build Tool**: Vite 5
- **UI Library**: shadcn/ui
- **Styling**: Tailwind CSS
- **HTTP Client**: Axios
- **Routing**: React Router DOM

## 📁 Project Structure

```
resu-genious-builder/
├── backend/              # Python Flask backend
│   ├── api/             # REST API endpoints
│   ├── models/          # Database models
│   ├── services/        # Business logic (NLP, parsing)
│   ├── utils/           # Helper functions
│   └── uploads/         # Resume storage
├── src/                 # React frontend
│   ├── components/      # UI components
│   ├── pages/          # Page components
│   ├── lib/            # API client & utilities
│   └── contexts/       # React contexts
└── docker-compose.yml  # Container orchestration
```

## 🔧 Configuration

### Backend (.env)

```env
FLASK_ENV=development
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
DATABASE_URL=sqlite:///resume_optimizer.db
FRONTEND_URL=http://localhost:8080
```

### Frontend (.env)

```env
VITE_API_URL=http://localhost:5000/api
```

## 📚 API Documentation

### Authentication

- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/profile` - Get user profile

### Resume Management

- `POST /api/resume/upload` - Upload resume
- `POST /api/resume/analyze` - Analyze vs job description
- `GET /api/resume/list` - List all user resumes
- `DELETE /api/resume/{id}` - Delete resume

See [backend/README.md](backend/README.md) for complete API documentation.

## 🧪 Testing

### Backend Tests

```powershell
cd backend
pytest
```

### Frontend Tests

```powershell
npm test
```

## 🎓 For Students & Fresh Graduates

ResuGenious was built specifically for:

- 🎓 Fresh graduates entering the job market
- 💻 Tech students (software development, AI, cybersecurity)
- 🌍 Job seekers in emerging markets
- 📈 Anyone looking to improve their ATS score

## 🗺 Roadmap

### Phase 1 (Current - MVP)

- [x] Basic resume parsing (PDF/DOCX)
- [x] NLP-based analysis
- [x] User authentication
- [x] ATS scoring
- [ ] PDF export functionality

### Phase 2

- [ ] Resume templates
- [ ] LinkedIn profile import
- [ ] Cover letter generation
- [ ] Email verification

### Phase 3

- [ ] Advanced NLP (Hugging Face transformers)
- [ ] Industry-specific optimization
- [ ] Interview question prediction
- [ ] Premium subscription tier

## 🤝 Lovable Integration

**URL**: https://lovable.dev/projects/a8b1ba6f-4394-4349-bd44-c4c185505fe0

**Use Lovable**

Simply visit the [Lovable Project](https://lovable.dev/projects/a8b1ba6f-4394-4349-bd44-c4c185505fe0) and start prompting.

Changes made via Lovable will be committed automatically to this repo.

**Use your preferred IDE**

If you want to work locally using your own IDE, you can clone this repo and push changes. Pushed changes will also be reflected in Lovable.

Follow these steps:

```sh
# Step 1: Clone the repository
git clone https://github.com/AyilaR/resu-genious-builder.git

# Step 2: Navigate to the project directory
cd resu-genious-builder
cd resu-genious-builder

# Step 3: Setup Backend
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows
pip install -r requirements.txt
python -m spacy download en_core_web_sm
cp .env.example .env
python app.py  # Backend runs on port 5000

# Step 4: Setup Frontend (new terminal)
cd ..
npm install
npm run dev  # Frontend runs on port 8080
```

See [PROJECT_SETUP.md](PROJECT_SETUP.md) for detailed setup instructions.

## 🚀 Deployment

### Deploy with Lovable

Simply open [Lovable](https://lovable.dev/projects/a8b1ba6f-4394-4349-bd44-c4c185505fe0) and click on Share → Publish.

### Deploy Backend (Heroku)

```powershell
# Install Heroku CLI
heroku login
heroku create resugenious-api
git subtree push --prefix backend heroku main
```

### Deploy Frontend (Vercel/Netlify)

```powershell
npm run build
# Deploy dist folder to your preferred hosting
```

## 🌐 Custom Domain

Yes, you can connect a custom domain!

To connect a domain, navigate to Project > Settings > Domains and click Connect Domain.

Read more: [Setting up a custom domain](https://docs.lovable.dev/features/custom-domain#custom-domain)

## 📊 Expected Outcomes

Based on industry benchmarks, ResuGenious aims to:

- 📈 Increase interview callbacks by 20-30%
- ⏱ Reduce job search time by improving resume quality
- 💪 Boost user confidence with data-driven insights
- 🎯 Help graduates understand ATS requirements

## 🔐 Security Features

- JWT-based authentication with token expiration
- Bcrypt password hashing
- CORS protection
- File type validation and size limits
- SQL injection prevention (ORM)
- Secure file storage

## 📝 License

MIT License - See LICENSE file for details

## 🙏 Acknowledgments

- Built with [Lovable](https://lovable.dev)
- UI components from [shadcn/ui](https://ui.shadcn.com)
- NLP powered by [spaCy](https://spacy.io)

## 📧 Contact & Support

- **GitHub Issues**: For bug reports and feature requests
- **Email**: support@resugenious.com
- **Documentation**: [PROJECT_SETUP.md](PROJECT_SETUP.md)

## 🌟 Star Us!

If ResuGenious helps you land your dream job, please consider giving us a star ⭐

---

**Built with ❤️ for fresh graduates seeking their dream jobs**

Made in Islamabad, Pakistan 🇵🇰 | Serving the world 🌍
