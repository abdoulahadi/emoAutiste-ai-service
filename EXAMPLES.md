# 📘 Exemples d'Utilisation de l'API

## Table des matières
1. [Analyse d'émotion simple](#1-analyse-démotion-simple)
2. [Analyse complète avec landmarks](#2-analyse-complète-avec-landmarks)
3. [Comparaison avec émotion cible](#3-comparaison-avec-émotion-cible)
4. [Génération de feedback](#4-génération-de-feedback)
5. [Workflow complet](#5-workflow-complet)
6. [Intégration Node.js](#6-intégration-nodejs)

---

## 1. Analyse d'émotion simple

### Python
```python
import requests
import base64

# Lire et encoder l'image
with open("photo_visage.jpg", "rb") as f:
    image_base64 = base64.b64encode(f.read()).decode('utf-8')

# Appeler l'API
response = requests.post(
    "http://localhost:8000/api/v1/analyze-emotion",
    headers={"X-API-Key": "your-api-key"},
    json={
        "image_base64": image_base64,
        "target_emotion": "joy",
        "include_landmarks": False,
        "include_detailed_scores": False
    }
)

result = response.json()
print(f"Émotion: {result['primary_emotion']}")
print(f"Confiance: {result['confidence']:.2%}")
```

### JavaScript/Node.js
```javascript
const axios = require('axios');
const fs = require('fs');

// Lire et encoder l'image
const imageBuffer = fs.readFileSync('photo_visage.jpg');
const imageBase64 = imageBuffer.toString('base64');

// Appeler l'API
const response = await axios.post(
  'http://localhost:8000/api/v1/analyze-emotion',
  {
    image_base64: imageBase64,
    target_emotion: 'joy',
    include_landmarks: false,
    include_detailed_scores: false
  },
  {
    headers: {
      'X-API-Key': 'your-api-key'
    }
  }
);

console.log(`Émotion: ${response.data.primary_emotion}`);
console.log(`Confiance: ${(response.data.confidence * 100).toFixed(2)}%`);
```

### cURL
```bash
curl -X POST "http://localhost:8000/api/v1/analyze-emotion" \
  -H "X-API-Key: your-api-key" \
  -H "Content-Type: application/json" \
  -d '{
    "image_base64": "'"$(base64 -w 0 photo_visage.jpg)"'",
    "target_emotion": "joy",
    "include_landmarks": false,
    "include_detailed_scores": false
  }'
```

---

## 2. Analyse complète avec landmarks

### Python
```python
import requests
import base64

with open("photo_visage.jpg", "rb") as f:
    image_base64 = base64.b64encode(f.read()).decode('utf-8')

response = requests.post(
    "http://localhost:8000/api/v1/analyze-emotion",
    headers={"X-API-Key": "your-api-key"},
    json={
        "image_base64": image_base64,
        "target_emotion": "joy",
        "include_landmarks": True,      # Inclure landmarks
        "include_detailed_scores": True  # Inclure tous les scores
    }
)

result = response.json()

# Afficher les résultats détaillés
print("=== ANALYSE COMPLÈTE ===")
print(f"Visage détecté: {result['face_detected']}")

if result['face_detected']:
    print(f"\nÉmotion principale: {result['primary_emotion']}")
    print(f"Confiance: {result['confidence']:.2%}")
    
    print("\nScores de toutes les émotions:")
    for emotion, score in result['all_emotions'].items():
        print(f"  {emotion}: {score:.2%}")
    
    print("\nQualité du visage:")
    quality = result['face_quality']
    print(f"  Luminosité: {quality['brightness']:.2f}")
    print(f"  Netteté: {quality['sharpness']:.2f}")
    print(f"  Alignement: {quality['frontal_alignment']:.2f}")
    
    print("\nLandmarks faciaux:")
    landmarks = result['facial_landmarks']
    print(f"  Total de points: {landmarks['total_points']}")
    print(f"  Points clés détectés: {len(landmarks['key_points'])}")
    
    print("\nMétadonnées:")
    metadata = result['processing_metadata']
    print(f"  Temps d'inférence: {metadata['inference_time_ms']}ms")
    print(f"  GPU utilisé: {metadata['gpu_used']}")
    
    if result.get('suggestions'):
        print("\nSuggestions:")
        for suggestion in result['suggestions']:
            print(f"  - {suggestion}")
else:
    print(f"Raison: {result['reason']}")
    print("\nSuggestions:")
    for suggestion in result['suggestions']:
        print(f"  - {suggestion}")
```

**Exemple de sortie:**
```
=== ANALYSE COMPLÈTE ===
Visage détecté: True

Émotion principale: joy
Confiance: 87.30%

Scores de toutes les émotions:
  joy: 87.30%
  neutral: 8.20%
  surprise: 3.10%
  sad: 0.80%
  angry: 0.40%
  fear: 0.15%
  disgust: 0.05%

Qualité du visage:
  Luminosité: 0.65
  Netteté: 0.82
  Alignement: 0.91

Landmarks faciaux:
  Total de points: 468
  Points clés détectés: 8

Métadonnées:
  Temps d'inférence: 345ms
  GPU utilisé: False
```

---

## 3. Comparaison avec émotion cible

### Python
```python
import requests

# Données de l'émotion détectée (obtenues de /analyze-emotion)
detected_emotion = "joy"
detected_confidence = 0.87
detected_landmarks = {
    "total_points": 468,
    "key_points": {
        "left_eye_center": [120, 80],
        "right_eye_center": [180, 80],
        "nose_tip": [150, 120],
        "mouth_left": [130, 160],
        "mouth_right": [170, 160],
        "mouth_center_top": [150, 155],
        "mouth_center_bottom": [150, 170]
    }
}

# Comparer avec la cible
response = requests.post(
    "http://localhost:8000/api/v1/compare",
    headers={"X-API-Key": "your-api-key"},
    json={
        "detected_emotion": detected_emotion,
        "detected_confidence": detected_confidence,
        "detected_landmarks": detected_landmarks,
        "target_emotion": "joy",
        "difficulty_level": "easy"  # easy, medium, ou hard
    }
)

result = response.json()

print("=== COMPARAISON ===")
print(f"Score de match: {result['match_score']}/100")
print(f"Match réussi: {'✅' if result['is_match'] else '❌'}")
print(f"Niveau de feedback: {result['feedback_level']}")

print("\nDétails de similarité:")
breakdown = result['similarity_breakdown']
print(f"  Forme de la bouche: {breakdown['mouth_shape']:.2f}")
print(f"  Ouverture des yeux: {breakdown['eye_opening']:.2f}")
print(f"  Position sourcils: {breakdown['eyebrow_position']:.2f}")

print("\nConseils personnalisés:")
for tip in result['personalized_tips']:
    print(f"  💡 {tip}")

adjustment = result['difficulty_adjustment']
print(f"\nAjustement de difficulté:")
print(f"  Niveau actuel: {adjustment['current_level']}")
print(f"  Recommandé: {adjustment['recommended_next']}")
print(f"  Raison: {adjustment['reason']}")
```

**Exemple de sortie:**
```
=== COMPARAISON ===
Score de match: 87/100
Match réussi: ✅
Niveau de feedback: excellent

Détails de similarité:
  Forme de la bouche: 0.90
  Ouverture des yeux: 0.80
  Position sourcils: 0.85

Conseils personnalisés:
  💡 Parfait ! Continue comme ça !

Ajustement de difficulté:
  Niveau actuel: easy
  Recommandé: medium
  Raison: Tu réussis très bien ! Essayons un niveau plus difficile.
```

---

## 4. Génération de feedback

### Python
```python
import requests

response = requests.post(
    "http://localhost:8000/api/v1/feedback",
    headers={"X-API-Key": "your-api-key"},
    json={
        "match_score": 87,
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

result = response.json()

feedback = result['feedback']
print("=== FEEDBACK ===")
print(f"Niveau: {feedback['level']}")
print(f"Message: {feedback['primary_message']}")

print("\nConseils spécifiques:")
for tip in feedback['specific_tips']:
    print(f"  ⭐ {tip}")

print(f"\nIndice visuel: {feedback['visual_cue']}")
print(f"Indice audio: {feedback['audio_cue']}")
print(f"Action suivante: {feedback['next_action']}")

guidance = result['adaptive_guidance']
print("\nGuidance adaptative:")
print(f"  Afficher vidéo démo: {'✅' if guidance['show_demo_video'] else '❌'}")
print(f"  Activer mode miroir: {'✅' if guidance['show_mirror_mode'] else '❌'}")
print(f"  Simplifier instructions: {'✅' if guidance['simplify_instructions'] else '❌'}")
```

**Exemple de sortie:**
```
=== FEEDBACK ===
Niveau: excellent
Message: Super ! Tu as fait un très beau sourire ! 🌟

Conseils spécifiques:
  ⭐ Parfait ! Continue comme ça !

Indice visuel: green_checkmark
Indice audio: success_sound.mp3
Action suivante: Passe à l'émotion suivante !

Guidance adaptative:
  Afficher vidéo démo: ❌
  Activer mode miroir: ❌
  Simplifier instructions: ❌
```

---

## 5. Workflow complet

### Python - Analyse complète d'une session
```python
import requests
import base64

API_URL = "http://localhost:8000/api/v1"
API_KEY = "your-api-key"
headers = {"X-API-Key": API_KEY}

def analyze_session(image_path, target_emotion, child_age, attempt_number):
    """Workflow complet d'analyse d'une session"""
    
    # 1. Lire et encoder l'image
    with open(image_path, "rb") as f:
        image_base64 = base64.b64encode(f.read()).decode('utf-8')
    
    # 2. Analyser l'émotion
    print("📸 Analyse de l'image...")
    analyze_response = requests.post(
        f"{API_URL}/analyze-emotion",
        headers=headers,
        json={
            "image_base64": image_base64,
            "target_emotion": target_emotion,
            "include_landmarks": True,
            "include_detailed_scores": True
        }
    )
    
    analysis = analyze_response.json()
    
    if not analysis['face_detected']:
        print(f"❌ Pas de visage détecté: {analysis['reason']}")
        print("Suggestions:")
        for suggestion in analysis['suggestions']:
            print(f"  - {suggestion}")
        return None
    
    print(f"✅ Émotion détectée: {analysis['primary_emotion']} ({analysis['confidence']:.2%})")
    
    # 3. Comparer avec la cible
    print("\n🎯 Comparaison avec la cible...")
    compare_response = requests.post(
        f"{API_URL}/compare",
        headers=headers,
        json={
            "detected_emotion": analysis['primary_emotion'],
            "detected_confidence": analysis['confidence'],
            "detected_landmarks": analysis['facial_landmarks'],
            "target_emotion": target_emotion,
            "difficulty_level": "easy"
        }
    )
    
    comparison = compare_response.json()
    print(f"Score: {comparison['match_score']}/100")
    print(f"Match: {'✅' if comparison['is_match'] else '❌'}")
    
    # 4. Générer le feedback
    print("\n💬 Génération du feedback...")
    feedback_response = requests.post(
        f"{API_URL}/feedback",
        headers=headers,
        json={
            "match_score": comparison['match_score'],
            "target_emotion": target_emotion,
            "detected_emotion": analysis['primary_emotion'],
            "attempt_number": attempt_number,
            "child_age": child_age,
            "similarity_breakdown": comparison['similarity_breakdown']
        }
    )
    
    feedback_data = feedback_response.json()
    feedback = feedback_data['feedback']
    
    print(f"Message: {feedback['primary_message']}")
    print(f"Conseils: {', '.join(feedback['specific_tips'])}")
    
    # 5. Retourner le résultat complet
    return {
        "analysis": analysis,
        "comparison": comparison,
        "feedback": feedback_data
    }

# Exemple d'utilisation
result = analyze_session(
    image_path="photo_enfant.jpg",
    target_emotion="joy",
    child_age=8,
    attempt_number=1
)

if result:
    print("\n✅ Session d'analyse terminée avec succès!")
```

---

## 6. Intégration Node.js

### Module réutilisable
```javascript
// emotionApi.js
const axios = require('axios');

class EmotionAPI {
  constructor(apiUrl, apiKey) {
    this.apiUrl = apiUrl;
    this.apiKey = apiKey;
    this.client = axios.create({
      baseURL: apiUrl,
      headers: {
        'X-API-Key': apiKey,
        'Content-Type': 'application/json'
      }
    });
  }

  async analyzeEmotion(imageBase64, targetEmotion, options = {}) {
    const response = await this.client.post('/analyze-emotion', {
      image_base64: imageBase64,
      target_emotion: targetEmotion,
      include_landmarks: options.includeLandmarks || true,
      include_detailed_scores: options.includeDetailedScores || true
    });
    return response.data;
  }

  async compareEmotion(detectedEmotion, confidence, landmarks, targetEmotion, difficulty = 'easy') {
    const response = await this.client.post('/compare', {
      detected_emotion: detectedEmotion,
      detected_confidence: confidence,
      detected_landmarks: landmarks,
      target_emotion: targetEmotion,
      difficulty_level: difficulty
    });
    return response.data;
  }

  async generateFeedback(matchScore, targetEmotion, detectedEmotion, attemptNumber, childAge, similarityBreakdown) {
    const response = await this.client.post('/feedback', {
      match_score: matchScore,
      target_emotion: targetEmotion,
      detected_emotion: detectedEmotion,
      attempt_number: attemptNumber,
      child_age: childAge,
      similarity_breakdown: similarityBreakdown
    });
    return response.data;
  }

  async healthCheck() {
    const response = await this.client.get('/health');
    return response.data;
  }
}

module.exports = EmotionAPI;
```

### Utilisation dans Express
```javascript
const express = require('express');
const EmotionAPI = require('./emotionApi');

const app = express();
app.use(express.json());

const emotionApi = new EmotionAPI(
  'http://localhost:8000/api/v1',
  process.env.PYTHON_API_KEY
);

app.post('/api/analyze-frame', async (req, res) => {
  try {
    const { imageBase64, targetEmotion, childAge, attemptNumber } = req.body;
    
    // 1. Analyser l'émotion
    const analysis = await emotionApi.analyzeEmotion(imageBase64, targetEmotion);
    
    if (!analysis.face_detected) {
      return res.status(400).json({
        success: false,
        message: 'Aucun visage détecté',
        suggestions: analysis.suggestions
      });
    }
    
    // 2. Comparer
    const comparison = await emotionApi.compareEmotion(
      analysis.primary_emotion,
      analysis.confidence,
      analysis.facial_landmarks,
      targetEmotion
    );
    
    // 3. Feedback
    const feedback = await emotionApi.generateFeedback(
      comparison.match_score,
      targetEmotion,
      analysis.primary_emotion,
      attemptNumber,
      childAge,
      comparison.similarity_breakdown
    );
    
    // 4. Réponse
    res.json({
      success: true,
      emotion: analysis.primary_emotion,
      confidence: analysis.confidence,
      matchScore: comparison.match_score,
      isMatch: comparison.is_match,
      feedback: feedback.feedback,
      adaptiveGuidance: feedback.adaptive_guidance
    });
    
  } catch (error) {
    console.error('Error:', error);
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
});

app.listen(3000, () => {
  console.log('Server running on port 3000');
});
```

---

## 📊 Exemples de réponses

### Succès - Visage détecté
```json
{
  "face_detected": true,
  "primary_emotion": "joy",
  "confidence": 0.873,
  "all_emotions": {
    "joy": 0.873,
    "neutral": 0.082,
    "surprise": 0.031,
    "sad": 0.008,
    "angry": 0.004,
    "fear": 0.002,
    "disgust": 0.000
  },
  "facial_landmarks": {
    "total_points": 468,
    "key_points": {
      "left_eye_center": [120, 80],
      "right_eye_center": [180, 80]
    }
  },
  "face_quality": {
    "brightness": 0.65,
    "sharpness": 0.82,
    "frontal_alignment": 0.91
  },
  "processing_metadata": {
    "model_version": "DeepFace-Emotion-v1.0",
    "inference_time_ms": 345,
    "gpu_used": false
  }
}
```

### Échec - Pas de visage
```json
{
  "face_detected": false,
  "primary_emotion": null,
  "confidence": null,
  "all_emotions": null,
  "facial_landmarks": null,
  "face_quality": null,
  "processing_metadata": {
    "model_version": "DeepFace-Emotion-v1.0",
    "inference_time_ms": 45,
    "gpu_used": false
  },
  "reason": "NO_FACE_DETECTED",
  "suggestions": [
    "Assure-toi que ton visage est bien visible",
    "Rapproche-toi de la caméra",
    "Vérifie l'éclairage de la pièce"
  ]
}
```

---

💡 **Astuce** : Consultez la documentation Swagger interactive à http://localhost:8000/docs pour tester directement l'API !
