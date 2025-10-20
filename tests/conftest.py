"""
Fixtures pytest pour les tests
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app
import base64
import os

@pytest.fixture
def client():
    """Client de test FastAPI"""
    return TestClient(app)

@pytest.fixture
def api_key():
    """API Key de test"""
    return os.getenv("API_KEY", "test-api-key")

@pytest.fixture
def valid_headers(api_key):
    """Headers valides avec API Key"""
    return {"X-API-Key": api_key}

@pytest.fixture
def sample_image_base64():
    """Image de test encodée en base64"""
    # Créer une image de test simple (100x100 pixels, blanc)
    from PIL import Image
    import io
    
    img = Image.new('RGB', (100, 100), color='white')
    buffer = io.BytesIO()
    img.save(buffer, format='JPEG')
    buffer.seek(0)
    
    return base64.b64encode(buffer.read()).decode('utf-8')

@pytest.fixture
def analyze_request_payload(sample_image_base64):
    """Payload de requête pour /analyze-emotion"""
    return {
        "image_base64": sample_image_base64,
        "target_emotion": "joy",
        "include_landmarks": True,
        "include_detailed_scores": True
    }

@pytest.fixture
def compare_request_payload():
    """Payload de requête pour /compare"""
    return {
        "detected_emotion": "joy",
        "detected_confidence": 0.85,
        "detected_landmarks": {
            "total_points": 468,
            "key_points": {
                "left_eye_center": [50, 50],
                "right_eye_center": [150, 50]
            }
        },
        "target_emotion": "joy",
        "difficulty_level": "easy"
    }

@pytest.fixture
def feedback_request_payload():
    """Payload de requête pour /feedback"""
    return {
        "match_score": 85,
        "target_emotion": "joy",
        "detected_emotion": "joy",
        "attempt_number": 1,
        "child_age": 8,
        "similarity_breakdown": {
            "mouth_shape": 0.9,
            "eye_opening": 0.8,
            "eyebrow_position": 0.85
        }
    }
