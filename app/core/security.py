"""
Validation de sécurité - API Key
"""
from fastapi import HTTPException, Security, status
from fastapi.security.api_key import APIKeyHeader
from app.core.config import settings

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

async def verify_api_key(api_key: str = Security(api_key_header)) -> str:
    """
    Vérifie que la clé API fournie est valide.
    
    Args:
        api_key: Clé API du header X-API-Key
        
    Returns:
        La clé API si valide
        
    Raises:
        HTTPException 403 si invalide ou absente
    """
    if api_key is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="API Key manquante. Fournir X-API-Key dans les headers."
        )
    
    if api_key != settings.api_key:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="API Key invalide"
        )
    
    return api_key
