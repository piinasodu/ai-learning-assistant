from app.db.supabase_client import get_supabase_client
from app.services.youtube_service import YouTubeService
from app.services.pdf_service import PDFService
from app.services.chunk_service import ChunkService
from app.services.embedding_service import EmbeddingService
from app.services.rag_service import RAGService
from app.services.flashcard_service import FlashcardService
from app.services.quiz_service import QuizService

def get_youtube_service():
    return YouTubeService()

def get_pdf_service():
    return PDFService()

def get_chunk_service():
    return ChunkService()

def get_embedding_service():
    return EmbeddingService()

def get_rag_service():
    return RAGService()

def get_flashcard_service():
    return FlashcardService()

def get_quiz_service():
    return QuizService()