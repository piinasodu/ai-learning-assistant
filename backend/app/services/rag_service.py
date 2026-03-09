from app.db.database import SessionLocal
from app.db.models import DocumentORM
from app.services.embedding_service import EmbeddingService
from typing import List
import uuid

class RAGService:
    """Service for Retrieval-Augmented Generation using SQLite."""

    def __init__(self):
        self.embedding_service = EmbeddingService()

    async def similarity_search(self, query: str, top_k: int = 5) -> List[str]:
        """Perform similarity search and return top chunks."""
        try:
            # Generate query embedding
            query_embedding = await self.embedding_service.generate_embedding(query)
            
            # Get database session
            db = SessionLocal()
            
            try:
                # Retrieve all documents with embeddings
                documents = db.query(DocumentORM).all()
                
                if not documents:
                    return []
                
                # Calculate similarity scores (cosine similarity)
                similarities = []
                for doc in documents:
                    if doc.embedding:
                        # Simple cosine similarity
                        similarity = self._cosine_similarity(query_embedding, doc.embedding)
                        similarities.append((doc.content, similarity))
                
                # Sort by similarity and return top_k
                similarities.sort(key=lambda x: x[1], reverse=True)
                chunks = [chunk for chunk, _ in similarities[:top_k]]
                
                return chunks
            finally:
                db.close()
        except Exception as e:
            raise ValueError(f"Failed to perform similarity search: {str(e)}")

    async def store_document(self, content: str, embedding: List[float], source: str):
        """Store document with embedding in SQLite."""
        try:
            db = SessionLocal()
            try:
                doc = DocumentORM(
                    id=str(uuid.uuid4()),
                    content=content,
                    embedding=embedding,
                    source=source
                )
                db.add(doc)
                db.commit()
            finally:
                db.close()
        except Exception as e:
            raise ValueError(f"Failed to store document: {str(e)}")

    def _cosine_similarity(self, a: List[float], b: List[float]) -> float:
        """Calculate cosine similarity between two vectors."""
        if not a or not b:
            return 0.0
        
        dot_product = sum(x * y for x, y in zip(a, b))
        magnitude_a = sum(x ** 2 for x in a) ** 0.5
        magnitude_b = sum(x ** 2 for x in b) ** 0.5
        
        if magnitude_a == 0 or magnitude_b == 0:
            return 0.0
        
        return dot_product / (magnitude_a * magnitude_b)