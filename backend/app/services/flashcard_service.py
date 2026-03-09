from openai import AsyncOpenAI
from app.config import config
from app.db.database import SessionLocal
from app.db.models import DocumentORM, FlashcardResponse
import json

class FlashcardService:
    """Service for generating flashcards using OpenAI."""

    def __init__(self):
        self.client = AsyncOpenAI(api_key=config.OPENAI_API_KEY)

    async def generate_flashcards(self) -> FlashcardResponse:
        """Generate flashcards from stored content."""
        try:
            db = SessionLocal()
            try:
                # Retrieve documents from database
                documents = db.query(DocumentORM).all()
                contents = [doc.content for doc in documents[:10]]  # Limit to avoid token limits
                combined_content = " ".join(contents)

                if not combined_content:
                    return FlashcardResponse(flashcards=[])

                prompt = f"""
Based on the following content, generate 10-15 flashcards.
Each flashcard should have a question and a concise answer.
Return only valid JSON in this format:
{{
    "flashcards": [
        {{"question": "Question text", "answer": "Answer text"}}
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
                return FlashcardResponse(**data)
            finally:
                db.close()
        except Exception as e:
            raise ValueError(f"Failed to generate flashcards: {str(e)}")