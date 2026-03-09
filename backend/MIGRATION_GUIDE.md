# Backend Migration to Flask & SQLite - Setup Guide

## ✅ Completed Conversions

### Framework & Database Changes
- ✅ **FastAPI → Flask**: Converted from async FastAPI to synchronous Flask
- ✅ **Supabase → SQLite**: Replaced Supabase with local SQLite database
- ✅ **pgvector → Custom Cosine Similarity**: Implemented Python-based similarity search

### Files Modified/Created

#### Core Application
- `app/main.py` - Converted to Flask app factory pattern
- `app/config.py` - Updated for SQLite, removed Supabase config
- `app/db/database.py` - NEW: SQLAlchemy engine and session management
- `app/db/models.py` - Converted to SQLAlchemy ORM
- `app/dependencies.py` - Updated imports, removed Supabase

#### Route Blueprints (NEW Flask structure)
- `app/routers/__init__.py` - NEW: Blueprint imports
- `app/routers/process_bp.py` - Converted process routes to Flask blueprint
- `app/routers/generate_bp.py` - Converted generation routes to Flask blueprint
- `app/routers/chat_bp.py` - Converted chat routes to Flask blueprint

#### Services (Updated for SQLAlchemy)
- `app/services/rag_service.py` - Refactored for SQLite with cosine similarity
- `app/services/flashcard_service.py` - Updated to use SQLAlchemy ORM
- `app/services/quiz_service.py` - Updated to use SQLAlchemy ORM

#### Package Files
- `requirements.txt` - Updated dependencies
- `.env.example` - NEW: Environment variables template

## 🚀 Setup Instructions

### 1. Install Python Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 2. Configure Environment Variables
```bash
# Copy the template
cp .env.example .env

# Edit .env and add your OpenAI API key
OPENAI_API_KEY=sk-your-actual-key-here
```

### 3. Initialize Database
The database will be automatically created on first run with SQLAlchemy tables defined in `app/db/models.py`. Tables include:
- `documents` - Stores chunked content with embeddings
- `chat_history` - Stores chat conversations

### 4. Run the Application
```bash
# From the backend directory
python -m flask run

# Or directly
python app/main.py
```

The API will be available at: `http://localhost:5000`

### 5. Available Endpoints

#### Processing
- **POST** `/api/process-video` - Process YouTube video
  ```json
  {"url": "https://youtu.be/..."}
  ```
- **POST** `/api/process-pdf` - Process PDF file
  - Form: multipart with `file` field

#### Generation
- **POST** `/api/generate-flashcards` - Generate flashcards from stored content
- **POST** `/api/generate-quiz` - Generate quiz questions

#### Chat
- **POST** `/api/chat` - Chat with RAG-enhanced AI
  ```json
  {
    "message": "Your question",
    "history": [
      {"role": "user", "content": "previous message"},
      {"role": "assistant", "content": "previous response"}
    ]
  }
  ```

#### Health Check
- **GET** `/health` - Server health check

## 📝 Key Changes from FastAPI to Flask

| Aspect | FastAPI | Flask |
|--------|---------|-------|
| Async Support | Native async/await | Using asyncio.run_until_complete() |
| Routing | Decorators on functions | Blueprint with route decorators |
| CORS | FastAPI.middleware | flask-cors CORS() |
| Database | Raw Supabase client | SQLAlchemy ORM |
| Request Body | Pydantic models | request.json |
| Response | Return models | jsonify() |
| File Upload | UploadFile | request.files |
| Error Handling | HTTPException | jsonify() + status codes |

## 🗄️ Database Schema

### documents table
- `id` (String, Primary Key)
- `content` (Text) - Document chunk
- `embedding` (Array of Floats) - OpenAI embeddings
- `source` (String) - Source reference (youtube: or pdf:)
- `created_at` (DateTime)

### chat_history table
- `id` (String, Primary Key)
- `user_message` (Text)
- `ai_response` (Text)
- `created_at` (DateTime)

## 🔍 Vector Search

The RAG service uses **cosine similarity** to find relevant documents:
- Query is embedded using OpenAI
- All stored documents are compared against query embedding
- Top-K matches are returned as context for LLM
- Similarity calculation is done in Python (cross-compatible with SQLite)

## ⚙️ Configuration

Edit `app/config.py` to change:
- `DATABASE_URL` - Change database location or type
- `OPENAI_API_KEY` - Your OpenAI API key
- `SECRET_KEY` - Flask secret (for production)

## 🐛 Troubleshooting

### Issue: Database locked
- SQLite is suitable for single-user/small deployments
- For production, migrate to PostgreSQL by changing `DATABASE_URL`

### Issue: Embedding storage
- Currently using ARRAY type (works with all databases)
- Stored as JSON string for SQLite compatibility

### Issue: Async operations
- Flask is synchronous by default
- Async operations wrapped with `asyncio.new_event_loop()`
- For production, consider using Celery for async tasks

## 🔄 Next Steps

1. **Setup React Frontend** - Build the frontend using React
2. **Database Migration** - For production, migrate to PostgreSQL
3. **Deployment** - Deploy using Gunicorn/Waitress
4. **API Documentation** - Add Flask-RESTX for Swagger docs

## 📦 Dependencies Used
- **flask** - Web framework
- **flask-cors** - CORS handling
- **sqlalchemy** - ORM
- **openai** - LLM & embeddings
- **pypdf** - PDF processing
- **youtube-transcript-api** - YouTube transcripts
- **tiktoken** - Token counting
- **pydantic** - Data validation
- **python-dotenv** - Environment variables
