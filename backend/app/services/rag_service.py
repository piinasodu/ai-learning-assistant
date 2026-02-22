from app.db.supabase_client import get_supabase_client
from app.services.embedding_service import EmbeddingService
from typing import List
import numpy as np

class RAGService:
    """Service for Retrieval-Augmented Generation using pgvector."""

    def __init__(self):
        self.supabase = get_supabase_client()
        self.embedding_service = EmbeddingService()

    async def similarity_search(self, query: str, top_k: int = 5) -> List[str]:
        """Perform similarity search and return top chunks."""
        try:
            query_embedding = await self.embedding_service.generate_embedding(query)
            
            # Use pgvector cosine similarity
            response = self.supabase.table('documents').select('content').order(
                'embedding <-> \'{}\''.format(','.join(map(str, query_embedding)))
            ).limit(top_k).execute()
            
            chunks = [row['content'] for row in response.data]
            return chunks
        except Exception as e:
            raise ValueError(f"Failed to perform similarity search: {str(e)}")

    async def store_document(self, content: str, embedding: List[float], source: str):
        """Store document with embedding in Supabase."""
        try:
            self.supabase.table('documents').insert({
                'content': content,
                'embedding': embedding,
                'source': source
            }).execute()
        except Exception as e:
            raise ValueError(f"Failed to store document: {str(e)}")