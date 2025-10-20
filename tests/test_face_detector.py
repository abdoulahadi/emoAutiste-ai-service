"""
Tests pour le détecteur de visages
"""
import pytest
import numpy as np
from app.models.face_detector import FaceDetector

def test_face_detector_initialization():
    """Test l'initialisation du détecteur"""
    detector = FaceDetector()
    assert detector is not None
    assert detector.detector is not None

def test_detect_no_face():
    """Test avec une image sans visage"""
    detector = FaceDetector()
    
    # Créer une image noire (pas de visage)
    image = np.zeros((224, 224, 3), dtype=np.uint8)
    
    face_detected, bbox, reason = detector.detect(image)
    
    assert face_detected is False
    assert bbox is None
    assert reason == "NO_FACE_DETECTED"

def test_assess_face_quality():
    """Test l'évaluation de la qualité du visage"""
    detector = FaceDetector()
    
    # Créer une image de test
    image = np.ones((224, 224, 3), dtype=np.uint8) * 128
    
    # Bbox fictif
    face_bbox = {"x": 50, "y": 50, "width": 100, "height": 100}
    
    quality = detector.assess_face_quality(image, face_bbox)
    
    assert "brightness" in quality
    assert "sharpness" in quality
    assert "frontal_alignment" in quality
    assert 0.0 <= quality["brightness"] <= 1.0
    assert 0.0 <= quality["sharpness"] <= 1.0
    assert 0.0 <= quality["frontal_alignment"] <= 1.0
