# AI Learning Assistant

A production-ready AI-powered learning platform with React frontend, Flask backend, SQLite database, and OpenAI integration.

## 📋 Tech Stack

- **Frontend**: React 18 + Vite + TailwindCSS + Axios
- **Backend**: Flask + SQLAlchemy ORM + SQLite
- **AI**: OpenAI Embeddings + GPT-4o + RAG Search
- **Features**: YouTube transcript extraction, PDF processing, flashcard generation, quiz creation, AI chat

## 🚀 Quick Start

### Prerequisites
- Node.js 16+ and npm
- Python 3.10+
- OpenAI API key

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/Scripts/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY

# Run server
python app/main.py
```

Backend runs on: **http://localhost:8000**

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend runs on: **http://localhost:3000**

## 📁 Project Structure

```
ai-learning-assistant/
├── backend/                    # Flask API server
│   ├── app/
│   │   ├── main.py            # Flask app factory
│   │   ├── config.py          # Configuration
│   │   ├── db/
│   │   │   ├── database.py    # SQLAlchemy setup
│   │   │   └── models.py      # ORM models
│   │   ├── routers/           # Flask blueprints
│   │   │   ├── process_bp.py  # Video/PDF processing
│   │   │   ├── generate_bp.py # Flashcards/Quiz generation
│   │   │   └── chat_bp.py     # Chat endpoint
│   │   └── services/          # Business logic
│   │       ├── rag_service.py
│   │       ├── embedding_service.py
│   │       ├── flashcard_service.py
│   │       ├── quiz_service.py
│   │       ├── youtube_service.py
│   │       ├── pdf_service.py
│   │       └── chunk_service.py
│   ├── requirements.txt
│   ├── .env.example
│   └── MIGRATION_GUIDE.md
│
├── frontend/                   # React Vite app
│   ├── src/
│   │   ├── components/
│   │   │   ├── VideoInput.jsx
│   │   │   ├── SummarySection.jsx
│   │   │   ├── FlashcardGrid.jsx
│   │   │   ├── QuizSection.jsx
│   │   │   └── ChatWindow.jsx
│   │   ├── services/
│   │   │   └── api.js         # API client
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── .env
│   └── README.md
│
└── README.md                  # This file
```

## ✨ Features

### 1. **Content Processing**
- Extract transcripts from YouTube videos
- Upload and parse PDF documents
- Automatic text chunking with overlap
- OpenAI embeddings for semantic search

### 2. **Learning Tools**
- **Flashcards**: Auto-generated study cards with flip animation
- **Quizzes**: Multiple-choice questions with scoring
- **Chat**: RAG-enhanced Q&A with document context
- **Summaries**: Content overview with processing metrics

### 3. **Backend API**
- `POST /api/process-video` - Process YouTube content
- `POST /api/process-pdf` - Upload PDF files
- `POST /api/chat` - Chat with RAG context
- `POST /api/generate-flashcards` - Generate study cards
- `POST /api/generate-quiz` - Generate quiz questions
- `GET /health` - Server health check

### 4. **User Experience**
- Responsive design (mobile, tablet, desktop)
- Real-time feedback and loading states
- Error handling with user-friendly messages
- Tab-based navigation
- Smooth animations and transitions

## 🔑 Environment Variables

### Backend (.env)
```
OPENAI_API_KEY=sk-your-key-here
DATABASE_URL=sqlite:///ailean.db
SECRET_KEY=your-secret-key
FLASK_ENV=development
```

### Frontend (.env)
```
VITE_API_BASE_URL=http://localhost:8000/api
```

## 📚 Database Schema

### documents table
- `id` (String, PK)
- `content` (Text)
- `embedding` (Array)
- `source` (String)
- `created_at` (DateTime)

### chat_history table
- `id` (String, PK)
- `user_message` (Text)
- `ai_response` (Text)
- `created_at` (DateTime)

## 🔄 How It Works

1. **Content Upload**
   - User provides YouTube URL or PDF file
   - Backend extracts and chunks content
   - OpenAI generates embeddings
   - Data stored in SQLite

2. **Search & Retrieve**
   - User asks question or requests flashcards
   - RAG service performs cosine similarity search
   - Most relevant chunks retrieved as context

3. **Generation**
   - OpenAI GPT-4o processes context + user request
   - Generates flashcards, quiz, or chat responses
   - Results sent to frontend

4. **Chat**
   - User message + conversation history sent to backend
   - RAG retrieves relevant document chunks
   - System prompt includes context
   - Streamed response to user

## 🛠️ Development

### Running Both Servers

Terminal 1 - Backend:
```bash
cd backend
source venv/Scripts/activate
python app/main.py
```

Terminal 2 - Frontend:
```bash
cd frontend
npm run dev
```

### Building for Production

```bash
# Backend
pip install gunicorn
gunicorn -w 4 app.main:app

# Frontend
npm run build
# Serve dist/ folder with any static host
```

## 📖 Documentation

- **Backend**: See [backend/MIGRATION_GUIDE.md](backend/MIGRATION_GUIDE.md)
- **Frontend**: See [frontend/README.md](frontend/README.md)

## 🐛 Troubleshooting

### Backend Issues
- **ModuleNotFoundError**: Run `pip install -r requirements.txt`
- **Database locked**: SQLite doesn't support concurrent access. For production, migrate to PostgreSQL
- **API timeout**: Increase timeout in vite.config.js proxy

### Frontend Issues
- **Can't connect to backend**: Ensure Flask is running on port 8000
- **Dependencies not installing**: Run `npm ci` instead of `npm install`
- **Port 3000 in use**: `npm run dev -- --port 3001`

### General Issues
- **CORS errors**: Verified Flask-CORS is enabled
- **OpenAI errors**: Check API key and rate limits
- **Embedding failures**: Verify OpenAI API key has embeddings access

## 📈 Performance Optimization

### Backend
- Use connection pooling for database
- Cache embeddings for frequently accessed chunks
- Implement pagination for large datasets
- Consider async task queue (Celery) for heavy processing

### Frontend
- Code splitting with dynamic imports
- Image optimization
- Lazy loading of components
- Service worker for offline support

## 🔐 Security Considerations

- Never commit .env files with real API keys
- Use environment variables for sensitive data
- Validate all user inputs
- Implement rate limiting on backend
- Use HTTPS in production
- Add authentication/authorization layers
- Sanitize user inputs

## 🤝 Contributing

Feel free to contribute improvements! Please:
1. Follow the existing code style
2. Create feature branches
3. Submit pull requests with clear descriptions
4. Test thoroughly before submitting

## 📄 License

MIT License - Feel free to use this project for learning and commercial purposes!

## 🎓 Learning Resources

- [React Docs](https://react.dev)
- [Vite Guide](https://vitejs.dev/guide/)
- [TailwindCSS](https://tailwindcss.com)
- [Flask Documentation](https://flask.palletsprojects.com)
- [OpenAI API](https://platform.openai.com/docs)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org)

## 📞 Support

For issues and questions:
1. Check existing documentation
2. Review troubleshooting sections
3. Check backend/frontend specific READMEs
4. Open an issue with clear description

---

**Ready to get started?** Follow the Quick Start section above! 🚀

### Backend
- **FastAPI** - Modern Python web framework
- **Python 3.11** - Programming language
- **Supabase** - PostgreSQL database with real-time features
- **pgvector** - Vector similarity search extension

### AI/ML
- **OpenAI GPT-4o** - Large language model for chat and generation
- **text-embedding-3-small** - Embedding model for semantic search
- **tiktoken** - Tokenization library

### External Services
- **YouTube Transcript API** - Extract transcripts from videos
- **pypdf** - PDF text extraction

##  Quick Start

### Prerequisites
- Node.js 18+
- Python 3.11+
- Supabase account
- OpenAI API key

### 1. Clone and Setup Frontend

```bash
cd aifullstack
npm install
npm run dev
```

### 2. Setup Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Environment Configuration

Create `.env` files in both frontend and backend directories:

#### Backend `.env`
```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_anon_key
OPENAI_API_KEY=your_openai_api_key
DATABASE_URL=your_supabase_database_url
```

#### Frontend `.env.local`
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

### 4. Database Setup

1. Create a new Supabase project
2. Enable pgvector extension:
```sql
CREATE EXTENSION vector;
```

3. Create tables:
```sql
-- Documents table for content chunks
CREATE TABLE documents (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    content TEXT NOT NULL,
    embedding VECTOR(1536),
    source TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Chat history table
CREATE TABLE chat_history (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_message TEXT NOT NULL,
    ai_response TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create vector index for similarity search
CREATE INDEX ON documents USING ivfflat (embedding vector_cosine_ops);
```

### 5. Run the Application

```bash
# Backend (Terminal 1)
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Frontend (Terminal 2)
cd aifullstack
npm run dev
```

Visit `http://localhost:3000` to access the application.

## How It Works

### Retrieval-Augmented Generation (RAG)

RAG enhances AI responses by combining retrieval from a knowledge base with generative capabilities:

1. **Content Processing**: Educational content is extracted from YouTube videos and PDFs
2. **Chunking**: Text is divided into semantically meaningful chunks (800 tokens with 100 token overlap)
3. **Embedding**: Each chunk is converted to a 1536-dimensional vector using OpenAI's embedding model
4. **Storage**: Vectors are stored in Supabase with pgvector for efficient similarity search
5. **Retrieval**: User queries are embedded and compared against stored vectors using cosine similarity
6. **Generation**: Top-k relevant chunks are provided as context to GPT-4o for accurate, contextual responses

### Content Processing Pipeline

1. **Upload**: Users upload YouTube URLs or PDF files
2. **Extraction**: Transcripts or text content is extracted
3. **Preprocessing**: Text is cleaned and normalized
4. **Chunking**: Content is split into manageable pieces
5. **Embedding**: Semantic vectors are generated
6. **Storage**: Content is indexed for retrieval

##  API Documentation

### Content Processing

#### Process YouTube Video
```http
POST /api/process-video
Content-Type: application/json

{
  "url": "https://www.youtube.com/watch?v=..."
}
```

#### Process PDF File
```http
POST /api/process-pdf
Content-Type: multipart/form-data

file: [PDF file]
```

### Content Generation

#### Generate Flashcards
```http
POST /api/generate-flashcards
```

Response:
```json
{
  "flashcards": [
    {
      "question": "What is machine learning?",
      "answer": "A subset of AI that enables systems to learn from data"
    }
  ]
}
```

#### Generate Quiz
```http
POST /api/generate-quiz
```

Response:
```json
{
  "quiz": [
    {
      "question": "What does AI stand for?",
      "options": ["Artificial Intelligence", "Automated Integration", "Advanced Imaging", "Active Interface"],
      "correct_answer": "A"
    }
  ]
}
```

### Chat Interface

#### Streaming Chat
```http
POST /api/chat
Content-Type: application/json

{
  "message": "Explain quantum computing",
  "history": [
    {"role": "user", "content": "What is AI?"},
    {"role": "assistant", "content": "AI stands for Artificial Intelligence..."}
  ]
}
```

Response: Server-Sent Events stream
```
data: {"content": "Quantum computing"}
data: {"content": " uses quantum mechanics"}
...
data: [DONE]
```

## Deployment

### Backend Deployment

#### Railway
1. Connect your GitHub repository
2. Set environment variables
3. Deploy automatically

#### Vercel (with serverless functions)
1. Use Vercel's Python runtime
2. Configure environment variables
3. Deploy with `vercel --prod`

### Frontend Deployment

#### Vercel
```bash
npm install -g vercel
vercel
```

#### Netlify
```bash
npm install -g netlify-cli
netlify deploy --prod
```

### Production Considerations

1. **Environment Variables**: Never commit API keys
2. **Database**: Use connection pooling for high traffic
3. **Caching**: Implement Redis for frequently accessed data
4. **Monitoring**: Set up logging and error tracking
5. **Security**: Enable HTTPS, validate inputs, rate limiting

##  Development

### Project Structure
```
/
├── aifullstack/          # Next.js frontend
│   ├── app/
│   │   ├── components/   # React components
│   │   ├── lib/          # Utilities
│   │   └── page.tsx      # Main page
│   └── ...
├── backend/              # FastAPI backend
│   ├── app/
│   │   ├── routers/      # API endpoints
│   │   ├── services/     # Business logic
│   │   └── db/           # Database models
│   └── ...
└── README.md
```

### Testing

```bash
# Frontend tests
cd aifullstack
npm test

# Backend tests
cd backend
pytest
```

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

##  License

MIT License - see LICENSE file for details.

##  Support

For questions or issues:
- Open an issue on GitHub
- Check the documentation
- Join our Discord community

---

Built with  using Next.js, FastAPI, and OpenAI