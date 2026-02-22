from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers.process import router as process_router
from app.routers.generate import router as generate_router
from app.routers.chat import router as chat_router
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="AI Learning Assistant API",
    description="Backend API for AI-powered learning assistant",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(process_router, prefix="/api", tags=["processing"])
app.include_router(generate_router, prefix="/api", tags=["generation"])
app.include_router(chat_router, prefix="/api", tags=["chat"])

@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "AI Learning Assistant API"}

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}