"""
Tests pour le détecteur d'émotions
"""
import pytest
import numpy as np
from app.models.emotion_detector import EmotionDetector

def test_emotion_detector_initialization():
    """Test l'initialisation du détecteur"""
    # Ce test peut être lent car il charge DeepFace
    detector = EmotionDetector()
    assert detector is not None

@pytest.mark.skip(reason="Nécessite une vraie image avec visage")
def test_analyze_emotion():
    """Test l'analyse d'émotion"""
    detector = EmotionDetector()
    
    # Créer une image de test (devrait contenir un visage)
    image = np.ones((224, 224, 3), dtype=np.uint8) * 128
    
    result = detector.analyze(image)
    
    assert "primary_emotion" in result
    assert "confidence" in result
    assert "all_emotions" in result
    assert "inference_time_ms" in result
    
    # Vérifier que l'émotion est valide
    valid_emotions = ["joy", "sad", "angry", "fear", "surprise", "disgust", "neutral"]
    assert result["primary_emotion"] in valid_emotions
    
    # Vérifier que la confiance est entre 0 et 1
    assert 0.0 <= result["confidence"] <= 1.0
