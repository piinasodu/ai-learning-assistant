from flask import Flask
from flask_cors import CORS
from app.db.database import init_db
from app.routers import process_bp, generate_bp, chat_bp
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def create_app():
    """Create and configure Flask app."""
    app = Flask(__name__)
    
    # Initialize database
    init_db()
    
    # CORS middleware
    CORS(app, origins=["*"])
    
    # Register blueprints
    app.register_blueprint(process_bp.bp, url_prefix="/api")
    app.register_blueprint(generate_bp.bp, url_prefix="/api")
    app.register_blueprint(chat_bp.bp, url_prefix="/api")
    
    @app.route("/", methods=["GET"])
    def root():
        """Root endpoint."""
        return {"message": "AI Learning Assistant API"}
    
    @app.route("/health", methods=["GET"])
    def health_check():
        """Health check endpoint."""
        return {"status": "healthy"}
    
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8000)