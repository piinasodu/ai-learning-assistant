from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from app.services.rag_service import RAGService
from app.services.embedding_service import EmbeddingService
from app.db.supabase_client import get_supabase_client
from app.db.models import ChatRequest, ChatMessage
from app.dependencies import get_rag_service
from openai import AsyncOpenAI
from app.config import config
import json

router = APIRouter()

@router.post("/chat")
async def chat(
    request: ChatRequest,
    rag_service: RAGService = get_rag_service()
):
    """Handle chat with streaming response."""
    try:
        # Perform similarity search
        relevant_chunks = await rag_service.similarity_search(request.message)
        context = "\n".join(relevant_chunks)
        
        # Build prompt with context and history
        history_text = "\n".join([f"{msg.role}: {msg.content}" for msg in request.history])
        prompt = f"""
        Context from documents:
        {context}
        
        Chat history:
        {history_text}
        
        User: {request.message}
        
        Assistant: """
        
        # Stream response
        client = AsyncOpenAI(api_key=config.OPENAI_API_KEY)
        
        async def generate():
            try:
                response = await client.chat.completions.create(
                    model="gpt-4o",
                    messages=[{"role": "user", "content": prompt}],
                    stream=True
                )
                
                full_response = ""
                async for chunk in response:
                    if chunk.choices[0].delta.content:
                        content = chunk.choices[0].delta.content
                        full_response += content
                        yield f"data: {json.dumps({'content': content})}\n\n"
                
                yield "data: [DONE]\n\n"
                
                # Store in chat history
                supabase = get_supabase_client()
                supabase.table('chat_history').insert({
                    'user_message': request.message,
                    'ai_response': full_response
                }).execute()
                
            except Exception as e:
                yield f"data: {json.dumps({'error': str(e)})}\n\n"
        
        return StreamingResponse(
            generate(),
            media_type="text/event-stream",
            headers={"Cache-Control": "no-cache", "Connection": "keep-alive"}
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))