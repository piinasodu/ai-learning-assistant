# AI Learning Assistant

A modern, AI-powered learning platform that processes educational content from YouTube videos and PDFs, generates interactive flashcards and quizzes, and provides conversational AI assistance through Retrieval-Augmented Generation (RAG).

##  Architecture

```mermaid
graph TB
    A[Frontend - Next.js] --> B[API Gateway]
    B --> C[Backend - FastAPI]
    C --> D[Supabase Postgres]
    C --> E[OpenAI API]
    D --> F[pgvector Extension]
    E --> G[Embeddings]
    E --> H[Chat Completion]

    subgraph "Data Flow"
        I[YouTube/PDF Upload] --> J[Text Extraction]
        J --> K[Chunking]
        K --> L[Embedding Generation]
        L --> M[Vector Storage]
        M --> N[RAG Retrieval]
        N --> O[AI Response]
    end

    subgraph "Frontend Components"
        P[UploadSection]
        Q[FlashcardGrid]
        R[QuizSection]
        S[ChatWindow]
    end

    subgraph "Backend Services"
        T[YouTubeService]
        U[PDFService]
        V[ChunkService]
        W[EmbeddingService]
        X[RAGService]
        Y[FlashcardService]
        Z[QuizService]
    end
```

##  Tech Stack

### Frontend
- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe JavaScript
- **TailwindCSS** - Utility-first CSS framework
- **React Hooks** - State management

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