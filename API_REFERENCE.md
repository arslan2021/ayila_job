# ResuGenious API Quick Reference

## 🔐 Authentication Required

All resume endpoints require `Authorization: Bearer <token>` header

---

## 📝 Authentication Endpoints

### Register User

```http
POST /api/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123",
  "full_name": "John Doe"
}

Response 201:
{
  "success": true,
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "full_name": "John Doe",
    "created_at": "2025-01-15T10:30:00",
    "resume_count": 0
  },
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Login

```http
POST /api/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}

Response 200:
{
  "success": true,
  "message": "Login successful",
  "user": { ...user_object... },
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Get Profile

```http
GET /api/auth/profile
Authorization: Bearer <token>

Response 200:
{
  "success": true,
  "user": {
    "id": 1,
    "email": "user@example.com",
    "full_name": "John Doe",
    "created_at": "2025-01-15T10:30:00",
    "resume_count": 3
  }
}
```

### Update Profile

```http
PUT /api/auth/profile
Authorization: Bearer <token>
Content-Type: application/json

{
  "full_name": "John Updated Doe",
  "password": "newpassword123"  // optional
}

Response 200:
{
  "success": true,
  "message": "Profile updated successfully",
  "user": { ...updated_user... }
}
```

---

## 📄 Resume Endpoints

### Upload Resume

```http
POST /api/resume/upload
Authorization: Bearer <token>
Content-Type: multipart/form-data

file: <resume.pdf or resume.docx>

Response 201:
{
  "success": true,
  "message": "Resume uploaded and parsed successfully",
  "resume": {
    "id": 1,
    "filename": "My_Resume.pdf",
    "file_type": "pdf",
    "file_size": 245760,
    "uploaded_at": "2025-01-15T11:00:00",
    "optimization_count": 0
  },
  "validation": {
    "is_valid": true,
    "issues": [],
    "warnings": [],
    "has_email": true,
    "has_phone": true
  },
  "preview": "John Doe\nSoftware Engineer..."
}
```

### Analyze Resume

```http
POST /api/resume/analyze
Authorization: Bearer <token>
Content-Type: application/json

{
  "resume_id": 1,
  "job_description": "We are looking for a Software Engineer with experience in Python, React, and AWS. Must have strong problem-solving skills..."
}

Response 200:
{
  "success": true,
  "message": "Analysis completed successfully",
  "optimization_id": 1,
  "analysis": {
    "id": 1,
    "resume_id": 1,
    "ats_score": 75.5,
    "keyword_matches": ["python", "react", "problem-solving", "software"],
    "missing_keywords": ["aws", "cloud", "deployment"],
    "suggestions": [
      {
        "type": "important",
        "category": "keywords",
        "message": "Add these important keywords: aws, cloud, deployment",
        "keywords": ["aws", "cloud", "deployment"],
        "priority": 2
      }
    ],
    "rephrasing_recommendations": [
      {
        "type": "impact",
        "message": "Replace weak phrases with strong action verbs.",
        "found": ["responsible for"],
        "suggestions": ["led", "developed", "implemented"]
      }
    ],
    "skill_gaps": ["aws", "docker", "kubernetes"],
    "created_at": "2025-01-15T11:05:00",
    "has_optimized_resume": false
  },
  "statistics": {
    "resume_word_count": 450,
    "job_word_count": 200,
    "keyword_match_rate": 65.5,
    "skill_match_rate": 70.0
  }
}
```

### List All Resumes

```http
GET /api/resume/list
Authorization: Bearer <token>

Response 200:
{
  "success": true,
  "resumes": [
    {
      "id": 1,
      "filename": "My_Resume.pdf",
      "file_type": "pdf",
      "file_size": 245760,
      "uploaded_at": "2025-01-15T11:00:00",
      "optimization_count": 2
    },
    {
      "id": 2,
      "filename": "Updated_Resume.docx",
      "file_type": "docx",
      "file_size": 189440,
      "uploaded_at": "2025-01-16T09:30:00",
      "optimization_count": 1
    }
  ],
  "count": 2
}
```

### Get Resume Details

```http
GET /api/resume/{resume_id}
Authorization: Bearer <token>

Response 200:
{
  "success": true,
  "resume": {
    "id": 1,
    "filename": "My_Resume.pdf",
    "file_type": "pdf",
    "file_size": 245760,
    "uploaded_at": "2025-01-15T11:00:00",
    "optimization_count": 2
  },
  "optimizations": [
    {
      "id": 1,
      "resume_id": 1,
      "ats_score": 75.5,
      "keyword_matches": [...],
      "missing_keywords": [...],
      "suggestions": [...],
      "created_at": "2025-01-15T11:05:00"
    }
  ]
}
```

### Delete Resume

```http
DELETE /api/resume/{resume_id}
Authorization: Bearer <token>

Response 200:
{
  "success": true,
  "message": "Resume deleted successfully"
}
```

### Get Optimization Result

```http
GET /api/resume/optimization/{optimization_id}
Authorization: Bearer <token>

Response 200:
{
  "success": true,
  "optimization": {
    "id": 1,
    "resume_id": 1,
    "ats_score": 75.5,
    "keyword_matches": ["python", "react", "javascript"],
    "missing_keywords": ["aws", "docker"],
    "suggestions": [...],
    "rephrasing_recommendations": [...],
    "skill_gaps": ["aws", "docker"],
    "created_at": "2025-01-15T11:05:00",
    "has_optimized_resume": false
  }
}
```

---

## 🏥 Health Check

```http
GET /api/health

Response 200:
{
  "status": "healthy",
  "service": "Resume Optimizer API",
  "version": "1.0.0"
}
```

---

## ⚠️ Error Responses

### 400 Bad Request

```json
{
  "error": "Missing required fields"
}
```

### 401 Unauthorized

```json
{
  "error": "Authorization token is missing"
}
```

### 404 Not Found

```json
{
  "error": "Resume not found"
}
```

### 409 Conflict

```json
{
  "error": "Email already registered"
}
```

### 500 Internal Server Error

```json
{
  "error": "Upload failed: <error_message>"
}
```

---

## 🔑 Using JWT Tokens

### Store Token (Frontend)

```javascript
// After login/register
localStorage.setItem("access_token", response.data.access_token);
```

### Include in Requests

```javascript
// Axios example
axios.get("/api/resume/list", {
  headers: {
    Authorization: `Bearer ${localStorage.getItem("access_token")}`,
  },
});
```

### Token Expiration

- Tokens expire after 7 days
- On 401 error, redirect to login
- Clear stored token on logout

---

## 📊 ATS Score Breakdown

### Score Range: 0-100

**90-100**: Excellent

- High keyword match
- All required skills present
- Perfect formatting

**70-89**: Good

- Most keywords present
- Most skills covered
- Minor improvements needed

**50-69**: Fair

- Some keywords missing
- Skill gaps identified
- Formatting issues

**0-49**: Needs Work

- Major keyword gaps
- Missing critical skills
- Significant improvements needed

---

## 🎯 Suggestion Types

### Critical (Priority 1)

- Major issues affecting ATS score
- Missing essential elements
- Red flags

### Important (Priority 2)

- Missing keywords
- Skill gaps
- Content improvements

### Warning (Priority 3)

- Length issues
- Formatting suggestions
- Nice-to-have improvements

---

## 💡 Tips for Testing

### Using curl (Windows PowerShell)

```powershell
# Register
curl -X POST http://localhost:5000/api/auth/register `
  -H "Content-Type: application/json" `
  -d '{\"email\":\"test@example.com\",\"password\":\"test123\",\"full_name\":\"Test User\"}'

# Login
$response = curl -X POST http://localhost:5000/api/auth/login `
  -H "Content-Type: application/json" `
  -d '{\"email\":\"test@example.com\",\"password\":\"test123\"}'

# Upload (save token first)
$token = "<your_token_here>"
curl -X POST http://localhost:5000/api/resume/upload `
  -H "Authorization: Bearer $token" `
  -F "file=@C:\path\to\resume.pdf"
```

### Using Postman

1. Create collection "ResuGenious"
2. Add environment variable `{{token}}`
3. Set up pre-request script to auto-add token
4. Test all endpoints

---

## 📖 Related Documentation

- [Full Setup Guide](PROJECT_SETUP.md)
- [Implementation Details](IMPLEMENTATION_SUMMARY.md)
- [Backend README](backend/README.md)
- [Main README](README.md)
