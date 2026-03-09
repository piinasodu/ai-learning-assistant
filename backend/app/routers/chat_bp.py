from flask import Blueprint, request, jsonify
from app.services.rag_service import RAGService
from app.dependencies import get_rag_service
from openai import OpenAI
from app.config import config
import asyncio

bp = Blueprint("chat", __name__)

@bp.route("/chat", methods=["POST"])
def chat():
    """Handle chat with streaming response."""
    try:
        data = request.json or {}
        message = data.get("message")
        history = data.get("history", [])
        
        if not message:
            return jsonify({"error": "Message is required"}), 400
        
        rag_service = get_rag_service()
        
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        try:
            relevant_chunks = loop.run_until_complete(rag_service.similarity_search(message))
            context = "\n".join(relevant_chunks) if relevant_chunks else "No relevant documents found."
        finally:
            loop.close()
        
        history_text = "\n".join([f"{msg.get('role')}: {msg.get('content')}" for msg in history])
        system_prompt = f"""You are a helpful AI assistant. Use the provided context to answer questions.

Context from documents:
{context}

Chat history:
{history_text}"""
        
        client = OpenAI(api_key=config.OPENAI_API_KEY)
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ],
            temperature=0.7
        )
        
        ai_response = response.choices[0].message.content
        return jsonify({"message": ai_response}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
