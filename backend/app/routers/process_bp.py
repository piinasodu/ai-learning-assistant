from flask import Blueprint, request, jsonify
from app.services.youtube_service import YouTubeService
from app.services.pdf_service import PDFService
from app.services.chunk_service import ChunkService
from app.services.embedding_service import EmbeddingService
from app.services.rag_service import RAGService
from app.dependencies import (
    get_youtube_service, get_pdf_service, get_chunk_service,
    get_embedding_service, get_rag_service
)
import tempfile
import os
import asyncio

bp = Blueprint('process', __name__)

@bp.route("/process-video", methods=["POST"])
def process_video():
    """Process YouTube video: extract transcript, chunk, embed, and store."""
    try:
        url = request.json.get("url")
        if not url:
            return jsonify({"error": "URL is required"}), 400
        
        # Initialize services
        youtube_service = get_youtube_service()
        chunk_service = get_chunk_service()
        embedding_service = get_embedding_service()
        rag_service = get_rag_service()
        
        # Run async operations
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        try:
            # Extract transcript
            transcript = loop.run_until_complete(youtube_service.extract_transcript(url))
            
            # Chunk text
            chunks = loop.run_until_complete(chunk_service.chunk_text(transcript))
            
            # Generate embeddings
            embeddings = loop.run_until_complete(embedding_service.generate_embeddings(chunks))
            
            # Store in database
            for chunk, embedding in zip(chunks, embeddings):
                loop.run_until_complete(rag_service.store_document(chunk, embedding, f"youtube:{url}"))
            
            return jsonify({
                "message": "Video processed successfully",
                "chunks": len(chunks)
            }), 200
        finally:
            loop.close()
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@bp.route("/process-pdf", methods=["POST"])
def process_pdf():
    """Process PDF file: extract text, chunk, embed, and store."""
    try:
        if "file" not in request.files:
            return jsonify({"error": "File is required"}), 400
        
        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "No file selected"}), 400
        
        if not file.filename.endswith(".pdf"):
            return jsonify({"error": "Only PDF files are supported"}), 400
        
        # Initialize services
        pdf_service = get_pdf_service()
        chunk_service = get_chunk_service()
        embedding_service = get_embedding_service()
        rag_service = get_rag_service()
        
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            file.save(tmp.name)
            tmp_path = tmp.name
        
        try:
            # Run async operations
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            
            try:
                # Extract text
                text = loop.run_until_complete(pdf_service.extract_text(tmp_path))
                
                # Chunk text
                chunks = loop.run_until_complete(chunk_service.chunk_text(text))
                
                # Generate embeddings
                embeddings = loop.run_until_complete(embedding_service.generate_embeddings(chunks))
                
                # Store in database
                for chunk, embedding in zip(chunks, embeddings):
                    loop.run_until_complete(rag_service.store_document(chunk, embedding, f"pdf:{file.filename}"))
                
                return jsonify({
                    "message": "PDF processed successfully",
                    "chunks": len(chunks)
                }), 200
            finally:
                loop.close()
        finally:
            os.unlink(tmp_path)
    except Exception as e:
        return jsonify({"error": str(e)}), 400
