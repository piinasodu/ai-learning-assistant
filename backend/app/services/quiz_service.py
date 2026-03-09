from openai import AsyncOpenAI
from app.config import config
from app.db.database import SessionLocal
from app.db.models import DocumentORM, QuizResponse
import json

class QuizService:
    """Service for generating quiz questions using OpenAI."""

    def __init__(self):
        self.client = AsyncOpenAI(api_key=config.OPENAI_API_KEY)

    async def generate_quiz(self) -> QuizResponse:
        """Generate quiz questions from stored content."""
        try:
            db = SessionLocal()
            try:
                # Retrieve documents from database
                documents = db.query(DocumentORM).all()
                contents = [doc.content for doc in documents[:10]]  # Limit to avoid token limits
                combined_content = " ".join(contents)

                if not combined_content:
                    return QuizResponse(quiz=[])

                prompt = f"""
Based on the following content, generate 5-10 multiple choice questions.
Each question should have 4 options (A, B, C, D) and indicate the correct answer.
Return only valid JSON in this format:
{{
    "quiz": [
        {{
            "question": "Question text",
            "options": ["A. Option1", "B. Option2", "C. Option3", "D. Option4"],
            "correct_answer": "A"
        }}
    ]
}}

Content: {combined_content}
"""

                response = await self.client.chat.completions.create(
                    model="gpt-4o",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.7
                )

                result = response.choices[0].message.content
                data = json.loads(result)
                return QuizResponse(**data)
            finally:
                db.close()
        except Exception as e:
            raise ValueError(f"Failed to generate quiz: {str(e)}")