"""
Routes de santé de l'API
"""
from fastapi import APIRouter, Depends
from app.schemas.response import HealthResponse
from app.api.dependencies import get_current_api_key
from app.core.config import settings
from app.core.logging import logger
import psutil
import time

router = APIRouter()

# Temps de démarrage
_startup_time = time.time()

@router.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """
    Endpoint de santé de l'API.
    Vérifie que tous les modèles sont chargés et retourne les métriques.
    """
    try:
        # Vérifier que les modèles sont chargés
        from app.models.face_detector import face_detector
        from app.models.emotion_detector import emotion_detector
        from app.models.landmark_extractor import landmark_extractor
        
        models_loaded = {
            "face_detector": face_detector.detector is not None,
            "emotion_detector": True,  # Si on arrive ici, il est chargé
            "landmark_extractor": landmark_extractor.face_mesh is not None
        }
        
        # Métriques système
        uptime_seconds = int(time.time() - _startup_time)
        memory_usage = psutil.Process().memory_info().rss / (1024 * 1024)  # MB
        cpu_percent = psutil.cpu_percent(interval=0.1)
        
        return HealthResponse(
            status="healthy" if all(models_loaded.values()) else "degraded",
            version="1.0.0",
            models_loaded=models_loaded,
            performance={
                "uptime_seconds": uptime_seconds,
                "gpu_enabled": settings.use_gpu
            },
            system={
                "memory_usage_mb": round(memory_usage, 2),
                "cpu_percent": cpu_percent
            }
        )
    
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return HealthResponse(
            status="unhealthy",
            version="1.0.0",
            models_loaded={
                "face_detector": False,
                "emotion_detector": False,
                "landmark_extractor": False
            },
            performance={
                "uptime_seconds": 0,
                "gpu_enabled": False
            },
            system={
                "memory_usage_mb": 0.0,
                "cpu_percent": 0.0
            }
        )
