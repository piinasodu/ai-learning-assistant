from sqlalchemy import Column, String, Float, DateTime, Text, Integer
from sqlalchemy.dialects.postgresql import ARRAY
from datetime import datetime
from app.db.database import Base
from pydantic import BaseModel
from typing import List, Optional

# SQLAlchemy ORM Models
class DocumentORM(Base):
    __tablename__ = "documents"

    id = Column(String, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    embedding = Column(ARRAY(Float), nullable=True)  # Will work with PostgreSQL, use JSON for SQLite fallback
    source = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class ChatHistoryORM(Base):
    __tablename__ = "chat_history"

    id = Column(String, primary_key=True, index=True)
    user_message = Column(Text, nullable=False)
    ai_response = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

# Pydantic models for API requests/responses
class Document(BaseModel):
    id: Optional[str] = None
    content: str
    embedding: Optional[List[float]] = None
    source: str
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class ChatHistory(BaseModel):
    id: Optional[str] = None
    user_message: str
    ai_response: str
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class Flashcard(BaseModel):
    question: str
    answer: str

class FlashcardResponse(BaseModel):
    flashcards: List[Flashcard]

class QuizQuestion(BaseModel):
    question: str
    options: List[str]
    correct_answer: str

class QuizResponse(BaseModel):
    quiz: List[QuizQuestion]

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    message: str
    history: List[ChatMessage]