"""
Tests pour les routes API
"""
import pytest
from fastapi import status

def test_root_endpoint(client):
    """Test la route racine"""
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "message" in data
    assert "version" in data
    assert data["status"] == "running"

def test_health_endpoint(client):
    """Test l'endpoint de santé"""
    response = client.get("/api/v1/health")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "status" in data
    assert "version" in data
    assert "models_loaded" in data

def test_analyze_emotion_without_api_key(client, analyze_request_payload):
    """Test l'analyse sans API key"""
    response = client.post("/api/v1/analyze-emotion", json=analyze_request_payload)
    assert response.status_code == status.HTTP_403_FORBIDDEN

def test_analyze_emotion_with_invalid_api_key(client, analyze_request_payload):
    """Test l'analyse avec API key invalide"""
    headers = {"X-API-Key": "invalid-key"}
    response = client.post(
        "/api/v1/analyze-emotion",
        json=analyze_request_payload,
        headers=headers
    )
    assert response.status_code == status.HTTP_403_FORBIDDEN

@pytest.mark.skip(reason="Nécessite une vraie image avec visage")
def test_analyze_emotion_success(client, valid_headers, analyze_request_payload):
    """Test l'analyse d'émotion avec succès"""
    response = client.post(
        "/api/v1/analyze-emotion",
        json=analyze_request_payload,
        headers=valid_headers
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "face_detected" in data
    assert "processing_metadata" in data

def test_compare_emotion_without_api_key(client, compare_request_payload):
    """Test la comparaison sans API key"""
    response = client.post("/api/v1/compare", json=compare_request_payload)
    assert response.status_code == status.HTTP_403_FORBIDDEN

def test_compare_emotion_success(client, valid_headers, compare_request_payload):
    """Test la comparaison avec succès"""
    response = client.post(
        "/api/v1/compare",
        json=compare_request_payload,
        headers=valid_headers
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "match_score" in data
    assert "is_match" in data
    assert "similarity_breakdown" in data
    assert "personalized_tips" in data

def test_feedback_without_api_key(client, feedback_request_payload):
    """Test le feedback sans API key"""
    response = client.post("/api/v1/feedback", json=feedback_request_payload)
    assert response.status_code == status.HTTP_403_FORBIDDEN

def test_feedback_success(client, valid_headers, feedback_request_payload):
    """Test le feedback avec succès"""
    response = client.post(
        "/api/v1/feedback",
        json=feedback_request_payload,
        headers=valid_headers
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert "feedback" in data
    assert "adaptive_guidance" in data
    
    feedback = data["feedback"]
    assert "level" in feedback
    assert "primary_message" in feedback
    assert "specific_tips" in feedback
