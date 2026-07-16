# WordFlow AI - Quick Start Guide
## Get Running in 5 Minutes

---

## Prerequisites

Ensure you have installed:
- Python 3.8+ ([Download](https://www.python.org/downloads/))
- MongoDB ([Download](https://www.mongodb.com/try/download/community))
- Git ([Download](https://git-scm.com/))

---

## Installation Steps

### 1. Clone Repository (if not already done)

```bash
cd path/to/your/projects
git clone https://github.com/yourusername/wordflow-ai.git
cd wordflow-ai
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This installs all required libraries:
- Flask & Flask-JWT for backend
- MongoDB client (PyMongo)
- NLP libraries (NLTK, TextBlob, spaCy, Transformers)
- Export libraries (python-docx, reportlab)
- And more...

### 4. Download NLTK Data

```bash
python -m nltk.downloader punkt stopwords
```

### 5. Setup MongoDB

**Option A: Local MongoDB**

```bash
# On Windows - if installed
mongod

# On macOS
brew services start mongodb-community

# On Linux
sudo systemctl start mongod
```

**Option B: MongoDB Atlas (Cloud - Easier)**

1. Go to https://www.mongodb.com/cloud/atlas
2. Create free account
3. Create cluster (free tier)
4. Get connection string
5. Copy to `.env` file (see below)

### 6. Create `.env` File

Copy `.env.example` to `.env`:

**Windows:**
```bash
copy .env.example .env
```

**macOS/Linux:**
```bash
cp .env.example .env
```

Edit `.env` with your configuration:

```env
FLASK_ENV=development
SECRET_KEY=your-secret-key-123
JWT_SECRET_KEY=your-jwt-secret-456

# Local MongoDB
MONGO_URI=mongodb://localhost:27017/wordflow_db

# OR MongoDB Atlas
# MONGO_URI=mongodb+srv://username:password@cluster.mongodb.net/wordflow_db

DEBUG=True
```

### 7. Run Application

```bash
python app.py
```

You should see:
```
 * Running on http://0.0.0.0:5001
 * Debug mode: on
```

### 8. Access in Browser

Open http://localhost:5001

---

## Verify Installation

### Check All Services

Visit these endpoints:

```bash
# Health Check
http://localhost:5001/api/health

# Should return:
{
  "status": "healthy",
  "service": "WordFlow AI",
  "version": "2.0.0",
  "features": [...]
}
```

### Test Text Generation

In the browser:
1. Go to http://localhost:5001
2. Click "Text Generation" tab
3. Enter training text
4. Enter start word
5. Click "Generate Text"

---

## Troubleshooting

### Error: "ModuleNotFoundError: No module named 'flask'"

**Solution:**
```bash
# Make sure virtual environment is activated
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

# Then install again
pip install -r requirements.txt
```

### Error: "MongoDB connection error"

**Solution:**
```bash
# Check MongoDB is running
# Windows Task Manager - look for mongod.exe

# Or start it manually:
mongod

# Verify connection string in .env
# Should be: mongodb://localhost:27017/wordflow_db
```

### Error: "NLTK data not found"

**Solution:**
```bash
python -m nltk.downloader punkt stopwords
```

### Error: "Port 5001 already in use"

**Solution:**
```bash
# Change port in code or stop other app
# Or use different port:
# Set FLASK_ENV and run:
python app.py --port 5002
```

### Error: "No module named 'transformers' "

**Solution:**
```bash
# Install transformers (large file, may take time)
pip install transformers torch

# Or skip - the app works without it (uses Markov chain instead)
```

---

## Project Structure Quick Reference

```
wordflow_project/
├── app.py                  ← Main application
├── config.py              ← Configuration
├── database.py            ← MongoDB setup
├── requirements.txt       ← Dependencies
├── .env                   ← Environment vars (DON'T COMMIT)
├── .env.example          ← Template for .env
│
├── ai_modules/           ← AI/NLP modules
│   ├── text_generator.py
│   ├── sentiment_analyzer.py
│   ├── grammar_checker.py
│   ├── keyword_extractor.py
│   ├── summarizer.py
│   └── translator.py
│
├── routes/               ← API endpoints
│   ├── generator.py
│   ├── analysis.py
│   ├── auth.py
│   └── translation_export.py
│
├── utils/                ← Utilities
│   ├── auth.py
│   └── export.py
│
├── templates/
│   └── index.html       ← Frontend HTML
│
├── static/
│   ├── css/
│   │   └── style.css    ← Styling
│   └── js/
│       └── script.js    ← API calls & interactions
│
├── exports/             ← Generated files
├── uploads/             ← User uploads
│
├── README.md            ← Full documentation
├── VIVA_Q_AND_A.md     ← Interview questions
└── DEPLOYMENT_GUIDE.md  ← Deployment instructions
```

---

## Common Commands

```bash
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Run application
python app.py

# Stop application
Ctrl + C

# Deactivate virtual environment
deactivate

# Installing new package
pip install package-name

# See installed packages
pip list

# Save current packages
pip freeze > requirements.txt

# Connect to MongoDB locally
mongo

# View MongoDB databases
show dbs

# Use WordFlow database
use wordflow_db

# View collections
show collections

# Check users
db.users.find()
```

---

## API Quick Test

### Using cURL

**Text Generation:**
```bash
curl -X POST http://localhost:5001/api/generate/text \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Machine learning is fascinating. It powers AI applications.",
    "start_word": "machine",
    "length": 10
  }'
```

**Sentiment Analysis:**
```bash
curl -X POST http://localhost:5001/api/analyze/sentiment \
  -H "Content-Type: application/json" \
  -d '{"text": "I love this project!"}'
```

### Using Python Requests

```python
import requests

# Text Generation
response = requests.post(
    'http://localhost:5001/api/generate/text',
    json={
        'text': 'Machine learning is amazing',
        'start_word': 'machine',
        'length': 10
    }
)
print(response.json())

# Sentiment Analysis
response = requests.post(
    'http://localhost:5001/api/analyze/sentiment',
    json={'text': 'This is wonderful!'}
)
print(response.json())
```

---

## Next Steps

1. **Explore the codebase**: Read through the modules
2. **Test all features**: Try each NLP tool
3. **Understand the flow**: Follow a request from frontend to database
4. **Customize**: Add your own AI modules
5. **Deploy**: Use DEPLOYMENT_GUIDE.md for cloud deployment
6. **Prepare viva**: Study VIVA_Q_AND_A.md

---

## Performance Tips

- Use dummy data for testing (don't process huge texts)
- API responses should be <500ms
- Large files may take time to process
- Download Transformers model only when needed

---

## Need Help?

1. Check README.md for detailed documentation
2. Review VIVA_Q_AND_A.md for technical concepts
3. Check DEPLOYMENT_GUIDE.md for deployment help
4. Test APIs using Postman: https://www.postman.com/
5. Browse code comments and docstrings

---

## Demo Walkthrough

```
1. Open http://localhost:5001
2. Select "Text Generation" tab
3. Paste training text (any paragraph)
4. Enter start word (e.g., "the")
5. Click "Generate Text"
6. Try other tabs: Sentiment, Grammar, Keywords, Summarize, Translate
7. View generated results
8. Experiment with different inputs
```

---

**Congratulations! Your AI platform is ready to explore! 🎉**

Happy coding! 🚀
