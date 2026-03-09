from flask import Blueprint, request, jsonify
from app.services.flashcard_service import FlashcardService
from app.services.quiz_service import QuizService
from app.dependencies import get_flashcard_service, get_quiz_service
import asyncio

bp = Blueprint('generate', __name__)

@bp.route("/generate-flashcards", methods=["POST"])
def generate_flashcards():
    """Generate flashcards from stored content."""
    try:
        flashcard_service = get_flashcard_service()
        
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        try:
            result = loop.run_until_complete(flashcard_service.generate_flashcards())
            return jsonify(result.model_dump()), 200
        finally:
            loop.close()
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route("/generate-quiz", methods=["POST"])
def generate_quiz():
    """Generate quiz questions from stored content."""
    try:
        quiz_service = get_quiz_service()
        
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        try:
            result = loop.run_until_complete(quiz_service.generate_quiz())
            return jsonify(result.model_dump()), 200
        finally:
            loop.close()
    except Exception as e:
        return jsonify({"error": str(e)}), 500
