"""
Point d'entrée principal de l'API FastAPI
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import emotion, health
from app.core.logging import logger
from app.core.config import settings
import uvicorn

# Créer l'application FastAPI
app = FastAPI(
    title="API Reconnaissance d'Émotions Faciales",
    description="API pour jeu sérieux destiné aux enfants TSA",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En production, spécifier les origines autorisées
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Enregistrer les routes
app.include_router(health.router, prefix="/api/v1")
app.include_router(emotion.router, prefix="/api/v1")

@app.on_event("startup")
async def startup_event():
    """Événement de démarrage - Précharge les modèles ML"""
    logger.info("Starting API...")
    logger.info(f"API Host: {settings.api_host}:{settings.api_port}")
    logger.info(f"GPU Enabled: {settings.use_gpu}")
    
    try:
        # Importer pour forcer le chargement des modèles
        from app.models.face_detector import face_detector
        from app.models.emotion_detector import emotion_detector
        from app.models.landmark_extractor import landmark_extractor
        
        logger.info("All ML models loaded successfully")
    except Exception as e:
        logger.error(f"Error loading models: {str(e)}")
        raise

@app.on_event("shutdown")
async def shutdown_event():
    """Événement de fermeture"""
    logger.info("Shutting down API...")

@app.get("/")
async def root():
    """Route racine"""
    return {
        "message": "API Reconnaissance d'Émotions Faciales",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs"
    }

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.api_reload,
        log_level=settings.log_level.lower()
    )
