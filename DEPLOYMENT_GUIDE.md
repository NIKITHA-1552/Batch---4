# WordFlow AI - Deployment Guide
## Complete Instructions for Cloud Deployment

---

## Table of Contents
1. [Pre-Deployment Checklist](#pre-deployment-checklist)
2. [Local Production Testing](#local-production-testing)
3. [Render Deployment](#render-deployment-render-recommended)
4. [Railway Deployment](#railway-deployment)
5. [Troubleshooting](#troubleshooting)
6. [Post-Deployment](#post-deployment)

---

## Pre-Deployment Checklist

- [ ] All code pushed to GitHub
- [ ] `.env` file configured (not committed)
- [ ] `.gitignore` includes `.env`, `__pycache__`, `venv/`
- [ ] Secret keys changed from defaults
- [ ] Database connection tested
- [ ] All tests passing
- [ ] README.md complete
- [ ] Requirements.txt updated
- [ ] Static files optimized
- [ ] Error pages customized

---

## Local Production Testing

### 1. Test with Production Settings

```bash
# Set Flask environment to production
set FLASK_ENV=production
set DEBUG=False

# Test the application
python app.py

# Should run on http://0.0.0.0:5001
```

### 2. Test API Endpoints

```bash
# Test health endpoint
curl http://localhost:5001/api/health

# Test text generation
curl -X POST http://localhost:5001/api/generate/text \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Machine learning is amazing",
    "start_word": "machine",
    "length": 10
  }'

# Test sentiment analysis
curl -X POST http://localhost:5001/api/analyze/sentiment \
  -H "Content-Type: application/json" \
  -d '{"text": "I love this!"}'
```

### 3. Test Static Files

- [ ] CSS loads correctly
- [ ] JavaScript functions
- [ ] Images display
- [ ] Responsive design works

---

## Render Deployment (Recommended)

### Step 1: Prepare Repository

```bash
# Make sure everything is committed
git add .
git commit -m "Ready for deployment"
git push origin main

# Verify .gitignore includes:
.env
__pycache__
*.pyc
venv/
.DS_Store
uploads/
exports/
```

### Step 2: Create Render Account

1. Go to https://render.com
2. Sign up with GitHub account
3. Authorize Render to access your repositories

### Step 3: Create Web Service

1. Click "New" → "Web Service"
2. Select your GitHub repository
3. Connect the repository
4. Fill in the form:

```
Name: wordflow-ai (or your choice)
Environment: Python 3.9
Region: Choose nearest region
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app --workers 4 --bind 0.0.0.0:5001
```

### Step 4: Set Environment Variables

In Render Dashboard:

```
FLASK_ENV=production
SECRET_KEY=<generate strong key>
JWT_SECRET_KEY=<generate strong key>
MONGO_URI=<MongoDB Atlas connection string>
DEBUG=False
```

### Step 5: Connect MongoDB

**Option A: Use MongoDB Atlas (Recommended)**

1. Go to https://www.mongodb.com/cloud/atlas
2. Create free account
3. Create cluster
4. Get connection string
5. In `.env`:
   ```
   MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/wordflow_db?retryWrites=true&w=majority
   ```

**Option B: Use Render MongoDB Plugin**

1. In Render dashboard, create MongoDB service
2. Get connection string from service details
3. Copy to MONGO_URI in web service environment

### Step 6: Deploy

1. Click "Create Web Service"
2. Render automatically builds and deploys
3. View logs in real-time
4. Get deployment URL: `https://wordflow-ai.onrender.com`

### Step 7: Test Live Deployment

```bash
# Test health endpoint
curl https://wordflow-ai.onrender.com/api/health

# Access web interface
https://wordflow-ai.onrender.com
```

---

## Railway Deployment

### Step 1: Initialize Railway Project

```bash
# Install Railway CLI
npm i -g @railway/cli

# Login to Railway
railway login

# Create project
railway init
```

### Step 2: Configure Railway

Create `railway.yaml`:
```yaml
build:
  builder: dockerfile
start: gunicorn app:app --workers 4 --bind 0.0.0.0:5001
```

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["gunicorn", "app:app", "--workers", "4", "--bind", "0.0.0.0:5001"]
```

### Step 3: Add MongoDB

```bash
# Add MongoDB plugin
railway add --detach mongodb

# Get connection string from Railway dashboard
```

### Step 4: Set Environment Variables

```bash
railway variable set FLASK_ENV=production
railway variable set SECRET_KEY=<your-secret>
railway variable set JWT_SECRET_KEY=<your-jwt-secret>
railway variable set MONGO_URI=<mongodb-uri>
railway variable set DEBUG=False
```

### Step 5: Deploy

```bash
# Deploy to Railway
railway up

# Get URL
railway link
```

---

## Production Configuration

### `config.py` - Production Settings

```python
class ProductionConfig(Config):
    DEBUG = False
    TESTING = False
    MONGO_URI = os.getenv('MONGO_URI')
    
    # Security
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    PREFERRED_URL_SCHEME = 'https'
    
    # Performance
    JSON_SORT_KEYS = False
    JSONIFY_PRETTYPRINT_REGULAR = False
```

### CORS Configuration

```python
from flask_cors import CORS

CORS(app, resources={
    r"/api/*": {
        "origins": ["https://yourdomain.com"],
        "allow_headers": ["Content-Type", "Authorization"],
        "methods": ["GET", "POST", "OPTIONS"]
    }
})
```

### Error Logging

```python
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    if not os.path.exists('logs'):
        os.mkdir('logs')
    
    file_handler = RotatingFileHandler('logs/wordflow.log',
                                      maxBytes=10240,
                                      backupCount=10)
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    file_handler.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)
```

---

## Database Migration

### Create Production Database

```bash
# Connect to MongoDB Atlas
mongo "mongodb+srv://username:password@cluster.mongodb.net/wordflow_db"

# Initialize collections
db.createCollection("users")
db.createCollection("history")
db.createCollection("analytics")

# Create indexes
db.users.createIndex({ "email": 1 }, { unique: true })
db.history.createIndex({ "user_id": 1, "created_at": -1 })
db.analytics.createIndex({ "user_id": 1, "timestamp": -1 })
```

---

## SSL/HTTPS Configuration

### Enable HTTPS

Most cloud platforms handle HTTPS automatically, but configure:

```python
# app.py
from flask_talisman import Talisman

Talisman(app, force_https=True)
```

### Custom Domain

**On Render:**
1. Go to Settings → Custom Domain
2. Add your domain
3. Follow DNS configuration instructions

**On Railway:**
1. Add custom domain in Railway dashboard
2. Update DNS records
3. SSL certificate auto-generated

---

## Performance Optimization

### 1. Enable Caching

```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/api/health')
@cache.cached(timeout=300)
def health_check():
    return jsonify({'status': 'healthy'})
```

### 2. Database Optimization

```python
# Add indexes
db.users.createIndex({ "email": 1 }, { unique: true })
db.history.createIndex({ "user_id": 1, "created_at": -1 })
```

### 3. Minify Static Files

```bash
# Install tools
pip install cssmin jsmin

# Create minified versions
python -m jsmin static/script.js > static/script.min.js
```

---

## Monitoring & Logging

### Monitor Deployment

**Render Dashboard:**
- View logs in real-time
- Monitor CPU/Memory usage
- Check uptime

**Railway Dashboard:**
- View metrics
- Track deployments
- Monitor resource usage

### Set Up Alerts

```python
# Email on error
import smtplib
from email.mime.text import MIMEText

def send_error_alert(error_message):
    # Implementation for error notifications
    pass
```

---

## Troubleshooting

### Issue 1: Application crashes on startup

**Solution:**
```bash
# Check logs on Render/Railway
# Common causes:
# 1. Missing environment variables
# 2. Database connection failed
# 3. Required Python package not installed

# Fix:
# - Verify .env variables in deployment
# - Test database connection locally
# - Check requirements.txt is complete
```

### Issue 2: Database connection timeout

**Solution:**
```
# MongoDB Atlas specific:
1. Whitelist your deployment IP address
2. Check MongoDB URI format
3. Ensure network access is enabled
4. Verify credentials in URI
```

### Issue 3: Static files not loading

**Solution:**
```bash
# Configure static folder
app = Flask(__name__, static_folder='static', static_url_path='/static')

# In production, use CDN or serve from cloud storage
```

### Issue 4: API timeouts

**Solution:**
```python
# Increase timeout
@app.route('/api/analyze/comprehensive', methods=['POST'])
def comprehensive_analysis():
    # This might take longer
    # Increase timeout in gunicorn
    pass
```

Launch command:
```bash
gunicorn app:app --workers 4 --timeout 60 --bind 0.0.0.0:5001
```

### Issue 5: Memory issues

**Solution:**
```bash
# Reduce workers if memory limited
gunicorn app:app --workers 2 --bind 0.0.0.0:5001

# Or use gevent worker (async)
pip install gevent
gunicorn app:app --worker-class gevent --workers 4
```

---

## Post-Deployment Checklist

- [ ] Application loads without errors
- [ ] All API endpoints working
- [ ] Database operations functional
- [ ] Authentication system working
- [ ] File uploads functional
- [ ] Email notifications (if enabled) working
- [ ] Monitoring/logging active
- [ ] SSL certificate valid
- [ ] Custom domain active
- [ ] Performance acceptable
- [ ] Backups scheduled
- [ ] Support contacts documented

---

## Security Hardening

### 1. Secret Key Rotation

```python
# Generate new secret keys
import secrets
secrets.token_urlsafe(32)
```

### 2. Rate Limiting

```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/api/analyze')
@limiter.limit("10/minute")
def analyze():
    pass
```

### 3. CORS Hardening

```python
CORS(app, 
     origins=["https://yourdomain.com"],
     allow_headers=["Content-Type", "Authorization"],
     methods=["GET", "POST", "OPTIONS"],
     max_age=3600)
```

### 4. Input Validation

```python
from flask_inputs import Inputs
from inputs import validators

# Validate all inputs to prevent injections
```

---

## Backup Strategy

### Automated Backups

**MongoDB Atlas:**
- Goes to MongoDB Atlas console
- Enable automated backups
- Set retention to 30 days

**Render:**
- Use Render Backups for databases
- Or externally backup to S3

---

## Custom Domain Setup (Example)

### For GoDaddy Domain

1. On Render/Railway, get nameservers
2. In GoDaddy DNS settings:
   - Set nameservers to Render/Railway
3. Wait for propagation (15-30 mins)
4. Verify at https://mxtoolbox.com

---

## Continuous Deployment

### Auto-Deploy on Push

**GitHub Actions Workflow:**

Create `.github/workflows/deploy.yml`:
```yaml
name: Deploy to Render
on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Render
        run: |
          curl https://api.render.com/deploy/srv-${{ secrets.RENDER_SERVICE_ID }}?key=${{ secrets.RENDER_API_KEY }}
```

---

## Rollback Procedure

If deployment fails:

**On Render:**
```
1. Go to Deployments tab
2. Find previous successful deployment
3. Click "Deploy" on that version
4. Application reverts to that version
```

**On Railway:**
```
1. View deployment history
2. Click on previous stable deployment
3. Redeploy that version
```

---

## Scaling Considerations

### Horizontal Scaling

```bash
# Increase worker processes
gunicorn app:app --workers 8 --bind 0.0.0.0:5001

# Use load balancing
# Nginx configuration for multiple instances
```

### Vertical Scaling

- Increase plan on Render/Railway
- Upgrade MongoDB plan
- Increase memory/CPU

---

## Final Deployment Commands

```bash
# Final checklist before deployment
pip freeze > requirements.txt
git add -A
git commit -m "Production deployment"
git push origin main

# On deployment platform:
# - Trigger manual deploy or wait for auto-deploy
# - Monitor logs
# - Test endpoints
# - Verify database connection
# - Check performance metrics
```

---

**Your application is now ready for production! 🚀**

For questions, refer to documentation:
- Render Docs: https://docs.render.com
- Railway Docs: https://docs.railway.app
- MongoDB Docs: https://docs.mongodb.com
