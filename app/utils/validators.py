"""
Validateurs personnalisés
"""
import re
from typing import Optional

def validate_emotion_type(emotion: str) -> bool:
    """Valide qu'une chaîne est un type d'émotion valide"""
    valid_emotions = ["joy", "sad", "angry", "fear", "surprise", "disgust", "neutral"]
    return emotion.lower() in valid_emotions

def validate_difficulty_level(difficulty: str) -> bool:
    """Valide qu'une chaîne est un niveau de difficulté valide"""
    valid_levels = ["easy", "medium", "hard"]
    return difficulty.lower() in valid_levels

def validate_age(age: int) -> bool:
    """Valide qu'un âge est dans une plage acceptable"""
    return 3 <= age <= 18

def validate_score(score: float) -> bool:
    """Valide qu'un score est entre 0 et 1"""
    return 0.0 <= score <= 1.0

def validate_confidence(confidence: float) -> bool:
    """Valide qu'un niveau de confiance est entre 0 et 1"""
    return 0.0 <= confidence <= 1.0
