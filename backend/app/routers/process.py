from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.youtube_service import YouTubeService
from app.services.pdf_service import PDFService
from app.services.chunk_service import ChunkService
from app.services.embedding_service import EmbeddingService
from app.services.rag_service import RAGService
from app.dependencies import get_youtube_service, get_pdf_service, get_chunk_service, get_embedding_service, get_rag_service
import tempfile
import os

router = APIRouter()

@router.post("/process-video")
async def process_video(
    url: str,
    youtube_service: YouTubeService = get_youtube_service(),
    chunk_service: ChunkService = get_chunk_service(),
    embedding_service: EmbeddingService = get_embedding_service(),
    rag_service: RAGService = get_rag_service()
):
    """Process YouTube video: extract transcript, chunk, embed, and store."""
    try:
        # Extract transcript
        transcript = await youtube_service.extract_transcript(url)
        
        # Chunk text
        chunks = await chunk_service.chunk_text(transcript)
        
        # Generate embeddings
        embeddings = await embedding_service.generate_embeddings(chunks)
        
        # Store in database
        for chunk, embedding in zip(chunks, embeddings):
            await rag_service.store_document(chunk, embedding, f"youtube:{url}")
        
        return {"message": "Video processed successfully", "chunks": len(chunks)}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/process-pdf")
async def process_pdf(
    file: UploadFile = File(...),
    pdf_service: PDFService = get_pdf_service(),
    chunk_service: ChunkService = get_chunk_service(),
    embedding_service: EmbeddingService = get_embedding_service(),
    rag_service: RAGService = get_rag_service()
):
    """Process PDF file: extract text, chunk, embed, and store."""
    try:
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
            temp_file.write(await file.read())
            temp_path = temp_file.name
        
        try:
            # Extract text
            text = await pdf_service.extract_text(temp_path)
            
            # Chunk text
            chunks = await chunk_service.chunk_text(text)
            
            # Generate embeddings
            embeddings = await embedding_service.generate_embeddings(chunks)
            
            # Store in database
            for chunk, embedding in zip(chunks, embeddings):
                await rag_service.store_document(chunk, embedding, f"pdf:{file.filename}")
            
            return {"message": "PDF processed successfully", "chunks": len(chunks)}
        finally:
            os.unlink(temp_path)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))