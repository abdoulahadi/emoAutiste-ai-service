"""
Configuration du système de logging
"""
import logging
import sys
from app.core.config import settings

def setup_logging():
    """Configure le logger de l'application"""
    
    # Configuration du format
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # Configuration du niveau
    log_level = getattr(logging, settings.log_level.upper(), logging.INFO)
    
    # Configuration du handler
    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(log_level)
    handler.setFormatter(logging.Formatter(log_format))
    
    # Configuration du logger racine
    logging.basicConfig(
        level=log_level,
        format=log_format,
        handlers=[handler]
    )
    
    return logging.getLogger(__name__)

# Logger global
logger = setup_logging()
