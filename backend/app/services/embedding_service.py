from openai import AsyncOpenAI
from app.config import config
from typing import List

class EmbeddingService:
    """Service for generating embeddings using OpenAI."""

    def __init__(self):
        self.client = AsyncOpenAI(api_key=config.OPENAI_API_KEY)

    async def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding for text using text-embedding-3-small."""
        try:
            response = await self.client.embeddings.create(
                input=text,
                model="text-embedding-3-small"
            )
            return response.data[0].embedding
        except Exception as e:
            raise ValueError(f"Failed to generate embedding: {str(e)}")

    async def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts."""
        try:
            response = await self.client.embeddings.create(
                input=texts,
                model="text-embedding-3-small"
            )
            return [data.embedding for data in response.data]
        except Exception as e:
            raise ValueError(f"Failed to generate embeddings: {str(e)}")