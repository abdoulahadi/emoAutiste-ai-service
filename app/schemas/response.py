"""
Schémas Pydantic pour les réponses API
"""
from pydantic import BaseModel, Field
from typing import Dict, List, Optional, Literal, Any

class FacialLandmarks(BaseModel):
    total_points: int
    key_points: Dict[str, List[float]]

class FaceQuality(BaseModel):
    brightness: float = Field(..., ge=0.0, le=1.0)
    sharpness: float = Field(..., ge=0.0, le=1.0)
    frontal_alignment: float = Field(..., ge=0.0, le=1.0)

class ProcessingMetadata(BaseModel):
    model_version: str
    inference_time_ms: int
    gpu_used: bool

class EmotionAnalysis(BaseModel):
    face_detected: bool
    primary_emotion: Optional[str] = None
    confidence: Optional[float] = None
    all_emotions: Optional[Dict[str, float]] = None
    facial_landmarks: Optional[FacialLandmarks] = None
    face_quality: Optional[FaceQuality] = None
    processing_metadata: ProcessingMetadata
    reason: Optional[str] = None  # Si face_detected = False
    suggestions: Optional[List[str]] = None

class SimilarityBreakdown(BaseModel):
    mouth_shape: float
    eye_opening: float
    eyebrow_position: float

class DifficultyAdjustment(BaseModel):
    current_level: str
    recommended_next: str
    reason: str

class ComparisonResult(BaseModel):
    match_score: int
    is_match: bool
    similarity_breakdown: SimilarityBreakdown
    feedback_level: Literal["excellent", "good", "needs_improvement", "try_again"]
    personalized_tips: List[str]
    difficulty_adjustment: DifficultyAdjustment

class AdaptiveGuidance(BaseModel):
    show_demo_video: bool
    show_mirror_mode: bool
    simplify_instructions: bool

class FeedbackData(BaseModel):
    level: str
    primary_message: str
    specific_tips: List[str]
    visual_cue: str
    audio_cue: str
    next_action: str

class FeedbackResponse(BaseModel):
    feedback: FeedbackData
    adaptive_guidance: AdaptiveGuidance

class HealthResponse(BaseModel):
    status: str
    version: str
    models_loaded: Dict[str, bool]
    performance: Dict[str, Any]
    system: Dict[str, float]
