import tiktoken
from typing import List

class ChunkService:
    """Service for chunking text into smaller pieces."""

    def __init__(self):
        self.encoding = tiktoken.get_encoding("cl100k_base")  # For GPT-4

    async def chunk_text(self, text: str, chunk_size: int = 800, overlap: int = 100) -> List[str]:
        """Chunk text into pieces of specified token size with overlap."""
        tokens = self.encoding.encode(text)
        chunks = []
        start = 0
        while start < len(tokens):
            end = min(start + chunk_size, len(tokens))
            chunk_tokens = tokens[start:end]
            chunk_text = self.encoding.decode(chunk_tokens)
            chunks.append(chunk_text)
            start += chunk_size - overlap
            if start >= len(tokens):
                break
        return chunks