"""
Schémas Pydantic pour les requêtes API
"""
from pydantic import BaseModel, Field, validator
from typing import Literal
import base64

EmotionType = Literal["joy", "sad", "angry", "fear", "surprise", "disgust", "neutral"]
DifficultyLevel = Literal["easy", "medium", "hard"]

class AnalyzeEmotionRequest(BaseModel):
    image_base64: str = Field(
        ..., 
        description="Image encodée en base64 (JPEG/PNG)",
        min_length=100
    )
    target_emotion: EmotionType = Field(
        ...,
        description="Émotion cible à comparer"
    )
    include_landmarks: bool = Field(
        default=True,
        description="Inclure les landmarks faciaux dans la réponse"
    )
    include_detailed_scores: bool = Field(
        default=True,
        description="Inclure les scores détaillés de toutes les émotions"
    )
    
    @validator('image_base64')
    def validate_base64(cls, v):
        """Valider que c'est du base64 valide"""
        try:
            base64.b64decode(v)
            return v
        except Exception:
            raise ValueError("image_base64 must be valid base64 string")

class CompareEmotionRequest(BaseModel):
    detected_emotion: EmotionType
    detected_confidence: float = Field(..., ge=0.0, le=1.0)
    detected_landmarks: dict
    target_emotion: EmotionType
    difficulty_level: DifficultyLevel = "easy"

class GenerateFeedbackRequest(BaseModel):
    match_score: int = Field(..., ge=0, le=100)
    target_emotion: EmotionType
    detected_emotion: EmotionType
    attempt_number: int = Field(..., ge=1)
    child_age: int = Field(..., ge=3, le=18)
    similarity_breakdown: dict
