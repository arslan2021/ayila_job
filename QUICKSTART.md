# 🚀 Quick Start Guide - How to Run ResuGenious

## Prerequisites Check

Before running, make sure you have:

- ✅ Python 3.10 or higher installed
- ✅ Node.js 18+ installed
- ✅ npm or bun installed

---

## 🎯 Running the Application (2 Steps)

### Step 1: Start the Backend (Flask API)

Open **PowerShell** and run these commands:

```powershell
# Navigate to backend directory
cd "d:\Techsnip Project\resu-genious-builder\backend"

# Run the automated setup script (does everything for you!)
.\start.ps1
```

**What this script does:**

1. ✅ Checks Python installation
2. ✅ Creates virtual environment (if needed)
3. ✅ Installs all Python dependencies
4. ✅ Downloads spaCy language model
5. ✅ Creates `.env` file from template
6. ✅ Starts the Flask server on port 5000

**Expected Output:**

```
✓ Found: Python 3.10.x
✓ Virtual environment created
✓ Dependencies installed
✓ spaCy model installed
✓ .env file created
================================
🎉 Setup complete! Starting server...

Backend will be available at: http://localhost:5000
================================

✓ Database tables created
✓ NLP service initialized with model: en_core_web_sm
🚀 Resume Optimizer API starting on http://0.0.0.0:5000
```

**Keep this terminal window open!** The backend server will run here.

---

### Step 2: Start the Frontend (React App)

Open a **NEW PowerShell terminal** and run:

```powershell
# Navigate to project root
cd "d:\Techsnip Project\resu-genious-builder"

# Install dependencies (first time only)
npm install

# Start the development server
npm run dev
```

**Expected Output:**

```
VITE v5.4.19  ready in 500 ms

➜  Local:   http://localhost:8080/
➜  Network: use --host to expose
➜  press h + enter to show help
```

**Your app is now running! 🎉**

---

## 🌐 Access the Application

### Frontend:

Open your browser and go to: **http://localhost:8080**

### Backend API:

The API runs at: **http://localhost:5000**

Test it: http://localhost:5000/api/health

---

## 🛑 If You Encounter Issues

### Issue 1: Python not found

**Error:** `python is not recognized...`

**Solution:**

1. Download Python from https://www.python.org/downloads/
2. During installation, check "Add Python to PATH"
3. Restart PowerShell

---

### Issue 2: PowerShell Script Execution Error

**Error:** `cannot be loaded because running scripts is disabled...`

**Solution:**

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then try again.

---

### Issue 3: Port Already in Use

**Error:** `Port 5000 is already in use`

**Solution - Find and kill the process:**

```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace <PID> with the number from above)
taskkill /PID <PID> /F
```

Or change the port in `backend/.env`:

```env
PORT=5001
```

---

### Issue 4: spaCy Model Download Fails

**Error:** `Can't find model 'en_core_web_sm'`

**Solution:**

```powershell
cd backend
.\venv\Scripts\Activate.ps1
python -m spacy download en_core_web_sm
```

---

### Issue 5: Frontend Dependencies Error

**Error:** `Cannot find module 'axios'` or similar

**Solution:**

```powershell
# Delete node_modules and reinstall
Remove-Item -Recurse -Force node_modules
npm install
```

---

## 🧪 Testing the Application

### 1. Test Backend Health

Open browser: http://localhost:5000/api/health

Expected response:

```json
{
  "status": "healthy",
  "service": "Resume Optimizer API",
  "version": "1.0.0"
}
```

### 2. Test Frontend

Open browser: http://localhost:8080

You should see the ResuGenious landing page.

### 3. Test Full Flow (Once Frontend Integration is Complete)

1. Go to http://localhost:8080/auth
2. Register a new account
3. Upload a resume
4. Paste a job description
5. Click "Analyze Resume"
6. View optimization results

---

## 🐳 Alternative: Using Docker (Optional)

If you prefer Docker:

```powershell
# Make sure Docker Desktop is running
docker-compose up --build
```

This starts both backend and frontend together!

- Frontend: http://localhost:8080
- Backend: http://localhost:5000

---

## 📝 Manual Setup (If Script Fails)

### Backend Manual Setup:

```powershell
cd backend

# Create virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Download spaCy model
python -m spacy download en_core_web_sm

# Create .env file
copy .env.example .env

# Run the app
python app.py
```

### Frontend Manual Setup:

```powershell
cd "d:\Techsnip Project\resu-genious-builder"

# Install dependencies
npm install

# Run the app
npm run dev
```

---

## 🔧 Environment Variables

### Backend (.env)

The `start.ps1` script creates this automatically, but you can edit:

```env
FLASK_ENV=development
SECRET_KEY=dev-secret-key
JWT_SECRET_KEY=dev-jwt-secret
DATABASE_URL=sqlite:///resume_optimizer.db
FRONTEND_URL=http://localhost:8080
PORT=5000
HOST=0.0.0.0
```

### Frontend (.env)

Create if it doesn't exist:

```env
VITE_API_URL=http://localhost:5000/api
```

---

## 📊 What You'll See When Running

### Terminal 1 (Backend):

```
🚀 ResuGenious Backend Setup
================================

Checking Python installation...
✓ Found: Python 3.10.11

✓ Virtual environment created
Installing Python packages...
✓ Dependencies installed

✓ spaCy model installed
✓ .env file created

================================
🎉 Setup complete! Starting server...

Backend will be available at: http://localhost:5000
================================

✓ Database tables created
✓ NLP service initialized with model: en_core_web_sm

🚀 Resume Optimizer API starting on http://0.0.0.0:5000
📝 Environment: development
🔗 Frontend URL: http://localhost:8080

 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server.
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://192.168.x.x:5000
```

### Terminal 2 (Frontend):

```
  VITE v5.4.19  ready in 823 ms

  ➜  Local:   http://localhost:8080/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help
```

---

## 🎯 Current Application Status

### ✅ What Works Now:

- Backend API (100% complete)
- Frontend UI (existing pages)
- User can browse the website

### ⚠️ What Needs Integration:

- Auth page needs to connect to backend
- Resume upload needs backend integration
- Analysis results display
- User dashboard

**Note:** The backend is fully functional. The frontend currently shows the UI but doesn't connect to the backend yet. Integration work is needed (see TODO list).

---

## 🆘 Getting Help

If you're stuck:

1. **Check the logs** in both terminal windows for error messages
2. **Review documentation:**

   - [PROJECT_SETUP.md](PROJECT_SETUP.md) - Detailed setup
   - [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) - What's implemented
   - [API_REFERENCE.md](API_REFERENCE.md) - API documentation

3. **Common commands:**

   ```powershell
   # Stop servers: Press Ctrl+C in each terminal

   # Restart backend:
   cd backend
   python app.py

   # Restart frontend:
   npm run dev
   ```

---

## ✅ Success Checklist

- [ ] Backend running on http://localhost:5000
- [ ] Frontend running on http://localhost:8080
- [ ] Health check works: http://localhost:5000/api/health
- [ ] Can see ResuGenious homepage at http://localhost:8080
- [ ] Both terminals showing no errors

**If all checked, you're ready to go! 🚀**

---

## 📞 Next Steps

Once both servers are running:

1. Open http://localhost:8080 in your browser
2. Explore the UI (Home, About, Contact pages work)
3. Go to /auth page (UI exists but not connected to backend yet)
4. See the TODO list for integration tasks

---

**Need more help?** Check the full documentation in PROJECT_SETUP.md
