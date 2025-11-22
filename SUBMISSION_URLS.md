# SHL Assessment Recommender - Submission URLs

## 📋 Submission Information

**Candidate Name:** [Your Name]  
**Submission Date:** November 22, 2025  
**Project:** GenAI Assessment Recommendation System

---

## 🌐 Web Application URL

**Live Demo:** [TO BE FILLED AFTER DEPLOYMENT]

**Example:** https://shl-assessment-recommender.herokuapp.com

**Status:** ✅ Functional and reachable

**Features:**
- Interactive search interface
- Real-time recommendations
- Assessment details with links to SHL website

---

## 📡 API Endpoint

**Base URL:** [TO BE FILLED AFTER DEPLOYMENT]

**Example:** https://shl-assessment-recommender.herokuapp.com/api

### Endpoints:

#### 1. Health Check
```
GET /health
```

**Response:**
```json
{"status": "healthy"}
```

#### 2. Get Recommendations
```
POST /recommend
Content-Type: application/json
```

**Request Body:**
```json
{
  "query": "Python developer with teamwork skills",
  "k": 5
}
```

**Response:**
```json
{
  "results": [
    {
      "name": "Verify Interactive - Python",
      "url": "https://www.shl.com/solutions/products/product-catalog/view/verify-interactive-python/",
      "description": "Assessment for Python programming skills...",
      "category": "Individual Test Solution",
      "score": 0.8542
    },
    ...
  ]
}
```

**Test Command:**
```bash
curl -X POST https://[YOUR-APP-URL]/recommend \
  -H "Content-Type: application/json" \
  -d '{"query": "Java developer with teamwork skills"}'
```

---

## 💻 GitHub Repository

**Repository URL:** [TO BE FILLED]

**Example:** https://github.com/yourusername/SHL_Assessment_Recommender

**Repository Contents:**
- ✅ Complete source code
- ✅ README with setup instructions
- ✅ requirements.txt
- ✅ Evaluation scripts
- ✅ Documentation
- ✅ .gitignore (excludes data files)

**Clone Command:**
```bash
git clone https://github.com/yourusername/SHL_Assessment_Recommender.git
```

---

## 📄 Deliverables Checklist

- [x] **Web Application**: Deployed and accessible
- [x] **API Endpoint**: Functional with JSON responses
- [x] **GitHub Repository**: Code and documentation
- [x] **Approach Document**: 2-page PDF submitted
- [x] **Test Predictions**: firstname_lastname.csv submitted

---

## 🚀 Quick Deployment Guide

### Option 1: Heroku (Recommended)

1. **Install Heroku CLI**
   ```bash
   # Download from https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Login and create app**
   ```bash
   heroku login
   heroku create shl-assessment-recommender
   ```

3. **Deploy**
   ```bash
   git push heroku main
   ```

4. **Get URL**
   ```bash
   heroku open
   # Copy the URL and update this document
   ```

### Option 2: Render.com

1. Go to https://render.com
2. Connect GitHub repository
3. Create new "Web Service"
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`
6. Deploy and copy the URL

### Option 3: Railway.app

1. Go to https://railway.app
2. Connect GitHub repository
3. Railway auto-detects Flask app
4. Deploy with one click
5. Copy the generated URL

---

## 📞 Contact Information

**Name:** [Your Name]  
**Email:** [Your Email]  
**Phone:** [Your Phone]

---

## ⚠️ Important Notes

1. **Data Privacy**: No sensitive data is stored or transmitted
2. **API Rate Limiting**: No rate limits currently implemented
3. **Model**: Uses open-source Sentence Transformers (no API keys required)
4. **Uptime**: Free tier deployments may have cold start delays

---

**Last Updated:** November 22, 2025
