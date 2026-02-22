from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class Document(BaseModel):
    id: Optional[str] = None
    content: str
    embedding: Optional[List[float]] = None
    source: str
    created_at: Optional[datetime] = None

class ChatHistory(BaseModel):
    id: Optional[str] = None
    user_message: str
    ai_response: str
    created_at: Optional[datetime] = None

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