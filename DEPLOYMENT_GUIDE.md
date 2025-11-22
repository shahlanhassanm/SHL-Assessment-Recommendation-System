# 🚀 Quick Deployment Guide - SHL Assessment Recommender

This guide will help you deploy your SHL Assessment Recommender to the cloud in under 10 minutes.

## 📋 Prerequisites

- [x] GitHub account
- [x] Git installed locally
- [ ] Choose deployment platform (Heroku/Render/Railway)

---

## Option 1: Deploy to Render.com (Recommended - Easiest)

### Why Render?
- ✅ Free tier available
- ✅ No credit card required
- ✅ Automatic deployments from GitHub
- ✅ Easy setup

### Steps:

1. **Push code to GitHub** (if not already done)
   ```bash
   cd c:\Users\LENOVO\SHL_Assessment_Recommender
   git init
   git add .
   git commit -m "Initial commit - SHL Assessment Recommender"
   
   # Create new repo on GitHub, then:
   git remote add origin https://github.com/YOUR_USERNAME/SHL_Assessment_Recommender.git
   git branch -M main
   git push -u origin main
   ```

2. **Sign up for Render**
   - Go to https://render.com
   - Sign up with GitHub account

3. **Create Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select `SHL_Assessment_Recommender`

4. **Configure Service**
   - **Name**: `shl-assessment-recommender`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Instance Type**: `Free`

5. **Add to requirements.txt** (if not present)
   ```bash
   echo "gunicorn==20.1.0" >> requirements.txt
   git add requirements.txt
   git commit -m "Add gunicorn for deployment"
   git push
   ```

6. **Deploy**
   - Click "Create Web Service"
   - Wait 3-5 minutes for deployment
   - Copy the URL (e.g., `https://shl-assessment-recommender.onrender.com`)

7. **Test**
   ```bash
   curl https://YOUR-APP-URL.onrender.com/health
   ```

---

## Option 2: Deploy to Railway.app (Fastest)

### Why Railway?
- ✅ One-click deployment
- ✅ Free tier ($5 credit/month)
- ✅ Auto-detects Flask apps

### Steps:

1. **Push to GitHub** (same as Option 1, step 1)

2. **Sign up for Railway**
   - Go to https://railway.app
   - Sign up with GitHub

3. **Deploy**
   - Click "New Project" → "Deploy from GitHub repo"
   - Select `SHL_Assessment_Recommender`
   - Railway auto-detects Python/Flask
   - Click "Deploy"

4. **Get URL**
   - Go to "Settings" → "Generate Domain"
   - Copy the URL

5. **Test**
   ```bash
   curl https://YOUR-APP.railway.app/health
   ```

---

## Option 3: Deploy to Heroku (Traditional)

### Why Heroku?
- ✅ Industry standard
- ✅ Free tier available (with credit card)
- ✅ Extensive documentation

### Steps:

1. **Install Heroku CLI**
   - Download from https://devcenter.heroku.com/articles/heroku-cli
   - Install and restart terminal

2. **Login**
   ```bash
   heroku login
   ```

3. **Create app**
   ```bash
   cd c:\Users\LENOVO\SHL_Assessment_Recommender
   heroku create shl-assessment-recommender
   ```

4. **Verify Procfile exists**
   ```bash
   cat Procfile
   # Should show: web: gunicorn app:app
   ```

5. **Deploy**
   ```bash
   git push heroku main
   ```

6. **Open app**
   ```bash
   heroku open
   ```

7. **View logs** (if issues)
   ```bash
   heroku logs --tail
   ```

---

## 🔧 Troubleshooting

### Issue: "Module not found" error

**Solution:** Add missing package to `requirements.txt`
```bash
pip freeze > requirements.txt
git add requirements.txt
git commit -m "Update requirements"
git push
```

### Issue: "Application error" on deployment

**Solution:** Check logs
- **Render**: Click "Logs" tab
- **Railway**: Click "Deployments" → "View Logs"
- **Heroku**: `heroku logs --tail`

### Issue: Slow first load (cold start)

**Explanation:** Free tiers sleep after inactivity. First request wakes the app (30-60s delay).

**Solution:** Upgrade to paid tier or use a service like UptimeRobot to ping every 5 minutes.

### Issue: Large model download timeout

**Solution:** The sentence-transformers model (~100MB) downloads on first run. If deployment times out:
1. Pre-download model locally
2. Commit model files to repo (not recommended - large size)
3. OR use a smaller model like `paraphrase-MiniLM-L3-v2`

---

## 📝 Post-Deployment Checklist

After successful deployment:

1. **Update SUBMISSION_URLS.md**
   - Fill in Web Application URL
   - Fill in API Endpoint URL
   - Fill in GitHub Repository URL

2. **Test API**
   ```bash
   curl -X POST https://YOUR-APP-URL/recommend \
     -H "Content-Type: application/json" \
     -d '{"query": "Python developer"}'
   ```

3. **Test Web Interface**
   - Open `https://YOUR-APP-URL` in browser
   - Try searching for "Java developer"
   - Verify results display correctly

4. **Update GitHub README**
   - Add live demo link
   - Add deployment badge

5. **Copy URLs to submission folder**
   - Update `Desktop/SHL_Submission/SUBMISSION_URLS.md`

---

## 🎯 Next Steps

1. ✅ Deploy application (choose one option above)
2. ✅ Test deployment thoroughly
3. ✅ Update SUBMISSION_URLS.md with actual URLs
4. ✅ Convert approach document to PDF
5. ✅ Rename predictions.csv to firstname_lastname.csv
6. ✅ Prepare final submission package

---

## 💡 Tips

- **Use Render or Railway** for quickest deployment
- **Keep free tier limitations in mind** (cold starts, limited resources)
- **Monitor deployment logs** for any errors
- **Test API endpoint** before submitting

---

## 📞 Need Help?

If you encounter issues:
1. Check deployment platform documentation
2. Review application logs
3. Verify all files are committed to GitHub
4. Ensure requirements.txt is complete

---

**Good luck with your deployment! 🚀**
