"""
Configuration de l'application avec Pydantic Settings.
Charge les variables d'environnement du fichier .env
"""
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # API
    api_key: str
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_reload: bool = False
    
    # ML Models
    model_cache_dir: str = "./ml_models"
    emotion_model_name: str = "Emotion"
    use_gpu: bool = False
    
    # Performance
    max_workers: int = 4
    enable_model_cache: bool = True
    
    # Logging
    log_level: str = "INFO"
    log_format: str = "json"
    
    # Image Processing
    max_image_size_mb: int = 5
    target_image_size: int = 224
    supported_formats: List[str] = ["jpg", "jpeg", "png"]
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
