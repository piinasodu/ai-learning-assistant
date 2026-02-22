from fastapi import APIRouter, HTTPException
from app.services.flashcard_service import FlashcardService
from app.services.quiz_service import QuizService
from app.db.models import FlashcardResponse, QuizResponse
from app.dependencies import get_flashcard_service, get_quiz_service

router = APIRouter()

@router.post("/generate-flashcards", response_model=FlashcardResponse)
async def generate_flashcards(
    flashcard_service: FlashcardService = get_flashcard_service()
):
    """Generate flashcards from stored content."""
    try:
        result = await flashcard_service.generate_flashcards()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate-quiz", response_model=QuizResponse)
async def generate_quiz(
    quiz_service: QuizService = get_quiz_service()
):
    """Generate quiz questions from stored content."""
    try:
        result = await quiz_service.generate_quiz()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))