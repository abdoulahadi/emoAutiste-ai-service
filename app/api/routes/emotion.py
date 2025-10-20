"""
Routes pour l'analyse d'émotions
"""
from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.request import (
    AnalyzeEmotionRequest,
    CompareEmotionRequest,
    GenerateFeedbackRequest
)
from app.schemas.response import (
    EmotionAnalysis,
    ComparisonResult,
    FeedbackResponse
)
from app.api.dependencies import get_current_api_key
from app.services.emotion_analysis import emotion_analysis_service
from app.models.feedback_generator import feedback_generator
from app.utils.image_utils import base64_to_image
from app.core.logging import logger

router = APIRouter()

@router.post(
    "/analyze-emotion",
    response_model=EmotionAnalysis,
    tags=["Emotion"],
    summary="Analyse une image pour détecter l'émotion"
)
async def analyze_emotion(
    request: AnalyzeEmotionRequest,
    api_key: str = Depends(get_current_api_key)
):
    """
    Analyse une image (base64) et détecte l'émotion exprimée.
    
    - **image_base64**: Image encodée en base64 (JPEG/PNG)
    - **target_emotion**: Émotion cible (joy, sad, angry, fear, surprise, disgust, neutral)
    - **include_landmarks**: Inclure les landmarks faciaux (défaut: true)
    - **include_detailed_scores**: Inclure les scores de toutes les émotions (défaut: true)
    
    Retourne:
    - Émotion détectée avec niveau de confiance
    - Landmarks faciaux (si demandé)
    - Qualité du visage (luminosité, netteté, alignement)
    - Métadonnées de traitement
    """
    try:
        # Convertir base64 en image
        logger.info("Converting base64 to image...")
        image = base64_to_image(request.image_base64)
        
        if image is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid image format or image too large"
            )
        
        # Analyser l'émotion
        result = await emotion_analysis_service.analyze_emotion(
            image=image,
            target_emotion=request.target_emotion,
            include_landmarks=request.include_landmarks,
            include_detailed_scores=request.include_detailed_scores
        )
        
        return EmotionAnalysis(**result)
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in analyze_emotion endpoint: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )

@router.post(
    "/compare",
    response_model=ComparisonResult,
    tags=["Emotion"],
    summary="Compare l'émotion détectée avec la cible"
)
async def compare_emotion(
    request: CompareEmotionRequest,
    api_key: str = Depends(get_current_api_key)
):
    """
    Compare l'émotion détectée avec l'émotion cible.
    
    - **detected_emotion**: Émotion détectée
    - **detected_confidence**: Niveau de confiance (0-1)
    - **detected_landmarks**: Landmarks faciaux détectés
    - **target_emotion**: Émotion cible
    - **difficulty_level**: Niveau de difficulté (easy, medium, hard)
    
    Retourne:
    - Score de correspondance (0-100)
    - Détails de similarité par partie du visage
    - Conseils personnalisés
    - Ajustement de difficulté recommandé
    """
    try:
        # Comparer avec la cible
        result = await emotion_analysis_service.compare_with_target(
            detected_emotion=request.detected_emotion,
            detected_confidence=request.detected_confidence,
            detected_landmarks=request.detected_landmarks,
            target_emotion=request.target_emotion,
            difficulty_level=request.difficulty_level,
            attempt_number=1  # Devrait venir du request si suivi de session
        )
        
        return ComparisonResult(**result)
    
    except Exception as e:
        logger.error(f"Error in compare_emotion endpoint: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )

@router.post(
    "/feedback",
    response_model=FeedbackResponse,
    tags=["Emotion"],
    summary="Génère un feedback pédagogique"
)
async def generate_feedback(
    request: GenerateFeedbackRequest,
    api_key: str = Depends(get_current_api_key)
):
    """
    Génère un feedback pédagogique adapté aux enfants TSA.
    
    - **match_score**: Score de correspondance (0-100)
    - **target_emotion**: Émotion cible
    - **detected_emotion**: Émotion détectée
    - **attempt_number**: Numéro de la tentative
    - **child_age**: Âge de l'enfant (3-18 ans)
    - **similarity_breakdown**: Détails de similarité
    
    Retourne:
    - Feedback avec message et conseils adaptés
    - Guidance adaptative (vidéo démo, mode miroir, etc.)
    """
    try:
        # Générer le feedback
        result = feedback_generator.generate(
            match_score=request.match_score,
            target_emotion=request.target_emotion,
            detected_emotion=request.detected_emotion,
            attempt_number=request.attempt_number,
            child_age=request.child_age,
            similarity_breakdown=request.similarity_breakdown,
            specific_tips=[]  # Sera rempli par le générateur
        )
        
        return FeedbackResponse(**result)
    
    except Exception as e:
        logger.error(f"Error in generate_feedback endpoint: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )
