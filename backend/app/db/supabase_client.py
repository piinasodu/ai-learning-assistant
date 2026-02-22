from supabase import create_client, Client
from app.config import config

def get_supabase_client() -> Client:
    """Get Supabase client instance."""
    return create_client(config.SUPABASE_URL, config.SUPABASE_KEY)