# 🚀 Complete Setup Guide

## Step-by-Step Setup Instructions

### ✅ Prerequisites Check
- [ ] Python 3.10 or higher installed
- [ ] Node.js 16+ and npm installed
- [ ] OpenAI API key obtained
- [ ] Git configured

```bash
# Verify installations
python --version
node --version
npm --version
```

---

## 📦 Backend Setup (Flask + SQLite)

### 1️⃣ Navigate to Backend
```bash
cd backend
```

### 2️⃣ Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

Expected packages:
- flask
- flask-cors
- sqlalchemy
- openai
- youtube-transcript-api
- pypdf
- tiktoken
- pydantic
- python-dotenv

### 4️⃣ Configure Environment
```bash
# Copy template
cp .env.example .env

# Edit .env and add:
OPENAI_API_KEY=sk-your-actual-api-key-here
DATABASE_URL=sqlite:///ailean.db
SECRET_KEY=your-secret-key-change-in-production
FLASK_ENV=development
```

### 5️⃣ Verify Installation
```bash
python -m py_compile app/main.py app/config.py
```

### 6️⃣ Run Backend Server
```bash
python app/main.py
```

Expected output:
```
 * Running on http://127.0.0.1:8000
 * WARNING: This is a development server. Do not use it in production.
```

✅ Backend is ready at: **http://localhost:8000**

---

## 🎨 Frontend Setup (React + Vite + TailwindCSS)

### 1️⃣ Navigate to Frontend
```bash
cd frontend
```

### 2️⃣ Install Dependencies
```bash
npm install
```

This installs:
- react & react-dom
- axios (for API calls)
- vite (build tool)
- tailwindcss (styling)
- @vitejs/plugin-react

### 3️⃣ Configure Environment
```bash
# Copy template
cp .env.example .env

# Verify content
cat .env
```

Should show:
```
VITE_API_BASE_URL=http://localhost:8000/api
```

### 4️⃣ Start Development Server
```bash
npm run dev
```

Expected output:
```
VITE v5.x.x  build xxx
➜  Local:   http://localhost:3000/
➜  Press q to quit
```

✅ Frontend is ready at: **http://localhost:3000**

---

## 🧪 Testing the Setup

### 1️⃣ Check Backend Health
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{"status": "healthy"}
```

### 2️⃣ Test Frontend
- Open **http://localhost:3000** in browser
- You should see the AI Learning Assistant interface
- Green status indicator in top right

### 3️⃣ Test Video Processing
1. Paste YouTube URL: `https://youtu.be/dQw4w9WgXcQ` (any valid video)
2. Click "Process Video"
3. Wait for processing to complete
4. View summary and chunk count

### 4️⃣ Test Flashcard Generation
1. Click "Flashcards" tab
2. Click "Generate Flashcards"
3. Click cards to flip between questions and answers

### 5️⃣ Test Quiz
1. Click "Quiz" tab
2. Click "Generate Quiz"
3. Answer all questions
4. View final score

### 6️⃣ Test Chat
1. Click "Chat" tab
2. Ask a question about the uploaded content
3. Receive AI response with document context

---

## 🆘 Troubleshooting

### Backend Won't Start

**Error**: `ModuleNotFoundError: No module named 'flask'`
```bash
# Solution: Reinstall dependencies
pip install -r requirements.txt
```

**Error**: `Port 8000 is already in use`
```bash
# Find and kill process
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :8000
kill -9 <PID>
```

**Error**: `OpenAI API key error`
```bash
# Verify .env file has correct key
cat .env | grep OPENAI
# Should show: OPENAI_API_KEY=sk-...
```

### Frontend Won't Start

**Error**: `npm: command not found`
```bash
# Install Node.js from nodejs.org
# Or use package manager:
# Windows: choco install nodejs
# macOS: brew install node
```

**Error**: Port 3000 already in use
```bash
npm run dev -- --port 3001
```

**Error**: Cannot connect to backend
```bash
# 1. Check backend is running
curl http://localhost:8000/health

# 2. Check vite.config.js proxy settings
# Should have: target: 'http://localhost:8000'

# 3. Clear browser cache (Ctrl+Shift+Delete)
```

### Can't Process Videos/PDFs

**Error**: `Failed to process video`
- Verify YouTube URL is valid and public
- Check YouTube transcript availability
- Ensure OpenAI API key is valid

**Error**: `Failed to process PDF`
- Ensure file is valid PDF (not image-based PDF)
- File size should be reasonable (<50MB)
- Use text-based PDFs, not scanned images

### Chat Not Working

**Error**: `No relevant documents found`
- First upload YouTube video or PDF
- Wait for processing to complete
- Try asking questions related to the content

**Error**: `OpenAI rate limit exceeded`
- Wait a few minutes before retrying
- Verify API key has proper rate limits
- Consider upgrading OpenAI plan

---

## 📋 Project Organization

### Key Directories

```
backend/
├── app/
│   ├── routers/          # API route blueprints
│   ├── services/         # Business logic
│   └── db/               # Database models
└── ailean.db             # SQLite database (auto-created)

frontend/
├── src/
│   ├── components/       # React components
│   ├── services/         # API client
│   └── App.jsx           # Main app
└── dist/                 # Production build
```

### Important Files

| File | Purpose |
|------|---------|
| `backend/.env` | Backend config with API key |
| `frontend/.env` | Frontend config with API URL |
| `backend/requirements.txt` | Python dependencies |
| `frontend/package.json` | Node.js dependencies |
| `backend/app/main.py` | Flask app entry point |
| `frontend/src/App.jsx` | React app entry point |

---

## 🚢 Deployment Checklist

- [ ] Backend works locally without errors
- [ ] Frontend connects to backend successfully
- [ ] All features tested (video, PDF, flashcards, quiz, chat)
- [ ] .env files configured correctly
- [ ] No sensitive data in version control
- [ ] Build succeeds: `npm run build`
- [ ] Production database configured
- [ ] API key limits verified
- [ ] CORS settings appropriate for domain
- [ ] HTTPS enabled for production

---

## 📞 Quick Reference

### Useful Commands

```bash
# Backend - Activate environment
source venv/Scripts/activate  # Windows
source venv/bin/activate      # macOS/Linux

# Backend - Run with auto-reload
python -m flask --app app.main run --reload

# Frontend - Build for production
npm run build

# Frontend - Preview production build
npm run preview

# Frontend - Lint code
npm run lint
```

### Useful URLs

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000/api |
| Health Check | http://localhost:8000/health |
| Swagger UI (if added) | http://localhost:8000/docs |

### Important Endpoints

```bash
# Process video
POST http://localhost:8000/api/process-video
Body: {"url": "https://youtu.be/..."}

# Chat
POST http://localhost:8000/api/chat
Body: {"message": "Question", "history": []}

# Generate flashcards
POST http://localhost:8000/api/generate-flashcards
Body: {}

# Generate quiz
POST http://localhost:8000/api/generate-quiz
Body: {}
```

---

## 📚 Next Steps

1. **Explore the code** - Understand component structure
2. **Customize styling** - Modify TailwindCSS in `frontend/src/index.css`
3. **Add features** - Create new components and API endpoints
4. **Deploy** - Push to Vercel (frontend) and Heroku/Railway (backend)
5. **Share** - Deploy and share with others!

---

## ✅ Setup Complete!

You now have a fully functional AI Learning Assistant! 🎉

- ✅ Flask backend with SQLAlchemy ORM
- ✅ React frontend with Vite & TailwindCSS
- ✅ SQLite database for document storage
- ✅ OpenAI integration for embeddings & LLM
- ✅ RAG search for context-aware responses

**Start with:**
1. Backend: `python app/main.py`
2. Frontend: `npm run dev`
3. Open http://localhost:3000 in browser

Happy learning! 🚀
