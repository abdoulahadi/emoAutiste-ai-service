"""
Dépendances FastAPI (auth, etc.)
"""
from fastapi import Depends
from app.core.security import verify_api_key

async def get_current_api_key(api_key: str = Depends(verify_api_key)) -> str:
    """
    Dépendance pour vérifier l'API key dans les routes.
    """
    return api_key
