"""
Script de test simple pour vérifier que l'API fonctionne
"""
import requests
import base64
from PIL import Image
import io

def create_test_image():
    """Créer une image de test simple"""
    img = Image.new('RGB', (300, 300), color='white')
    buffer = io.BytesIO()
    img.save(buffer, format='JPEG')
    buffer.seek(0)
    return base64.b64encode(buffer.read()).decode('utf-8')

def test_api():
    """Tester les endpoints de l'API"""
    
    # URL de base
    BASE_URL = "http://localhost:8000"
    API_KEY = "your-super-secret-api-key-here"  # Remplacer par votre clé
    
    headers = {
        "X-API-Key": API_KEY,
        "Content-Type": "application/json"
    }
    
    print("🧪 Tests de l'API Reconnaissance d'Émotions\n")
    
    # Test 1: Route racine
    print("1️⃣ Test de la route racine...")
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print("✅ Route racine OK")
            print(f"   {response.json()}\n")
        else:
            print(f"❌ Erreur: {response.status_code}\n")
    except Exception as e:
        print(f"❌ Erreur: {e}\n")
    
    # Test 2: Health check
    print("2️⃣ Test du health check...")
    try:
        response = requests.get(f"{BASE_URL}/api/v1/health")
        if response.status_code == 200:
            data = response.json()
            print("✅ Health check OK")
            print(f"   Status: {data['status']}")
            print(f"   Models: {data['models_loaded']}\n")
        else:
            print(f"❌ Erreur: {response.status_code}\n")
    except Exception as e:
        print(f"❌ Erreur: {e}\n")
    
    # Test 3: Analyser une émotion (sans vraie image)
    print("3️⃣ Test d'analyse d'émotion...")
    try:
        image_base64 = create_test_image()
        
        response = requests.post(
            f"{BASE_URL}/api/v1/analyze-emotion",
            headers=headers,
            json={
                "image_base64": image_base64,
                "target_emotion": "joy",
                "include_landmarks": True,
                "include_detailed_scores": True
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Analyse OK")
            print(f"   Visage détecté: {data['face_detected']}")
            if data['face_detected']:
                print(f"   Émotion: {data['primary_emotion']}")
                print(f"   Confiance: {data['confidence']}\n")
            else:
                print(f"   Raison: {data.get('reason', 'N/A')}\n")
        else:
            print(f"❌ Erreur: {response.status_code}")
            print(f"   {response.text}\n")
    except Exception as e:
        print(f"❌ Erreur: {e}\n")
    
    # Test 4: Comparer une émotion
    print("4️⃣ Test de comparaison...")
    try:
        response = requests.post(
            f"{BASE_URL}/api/v1/compare",
            headers=headers,
            json={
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
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Comparaison OK")
            print(f"   Score: {data['match_score']}/100")
            print(f"   Match: {data['is_match']}")
            print(f"   Niveau: {data['feedback_level']}\n")
        else:
            print(f"❌ Erreur: {response.status_code}\n")
    except Exception as e:
        print(f"❌ Erreur: {e}\n")
    
    # Test 5: Générer un feedback
    print("5️⃣ Test de génération de feedback...")
    try:
        response = requests.post(
            f"{BASE_URL}/api/v1/feedback",
            headers=headers,
            json={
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
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Feedback OK")
            print(f"   Niveau: {data['feedback']['level']}")
            print(f"   Message: {data['feedback']['primary_message']}")
            print(f"   Guidance: {data['adaptive_guidance']}\n")
        else:
            print(f"❌ Erreur: {response.status_code}\n")
    except Exception as e:
        print(f"❌ Erreur: {e}\n")
    
    print("✅ Tests terminés!")

if __name__ == "__main__":
    test_api()
