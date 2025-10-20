# API Python FastAPI - Reconnaissance d'Émotions Faciales

API de reconnaissance d'émotions faciales pour jeu sérieux destiné aux enfants atteints de TSA (Trouble du Spectre Autistique).

## 🎯 Fonctionnalités

- **Détection de visage** : MediaPipe Face Detection
- **Reconnaissance d'émotions** : DeepFace (7 émotions : joy, sad, angry, fear, surprise, disgust, neutral)
- **Extraction de landmarks** : MediaPipe Face Mesh (468 points)
- **Comparaison avec cible** : Score de similarité et conseils personnalisés
- **Feedback pédagogique** : Adapté aux enfants TSA selon l'âge et les tentatives
- **Guidance adaptative** : Vidéo démo, mode miroir, simplification des instructions

## 🚀 Installation

### Prérequis

- Python 3.8+
- pip ou conda

### Étapes d'installation

1. **Cloner le repository**
```bash
cd python-ai-service
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Configurer les variables d'environnement**
```bash
# Copier le fichier d'exemple
copy .env.example .env

# Éditer .env et configurer au minimum :
# API_KEY=votre-cle-secrete-ici
```

## 🏃 Démarrage

### Mode développement

```bash
python app/main.py
```

Ou avec uvicorn directement :

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Mode production

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

L'API sera accessible sur `http://localhost:8000`

Documentation interactive : `http://localhost:8000/docs`

## 📚 Utilisation de l'API

### Authentification

Toutes les routes (sauf `/` et `/health`) nécessitent une API Key dans le header :

```
X-API-Key: votre-cle-api
```

### Endpoints principaux

#### 1. Analyser une émotion

```http
POST /api/v1/analyze-emotion
Content-Type: application/json
X-API-Key: votre-cle-api

{
  "image_base64": "base64_encoded_image...",
  "target_emotion": "joy",
  "include_landmarks": true,
  "include_detailed_scores": true
}
```

**Réponse :**
```json
{
  "face_detected": true,
  "primary_emotion": "joy",
  "confidence": 0.87,
  "all_emotions": {
    "joy": 0.87,
    "neutral": 0.08,
    "surprise": 0.03,
    ...
  },
  "facial_landmarks": { ... },
  "face_quality": {
    "brightness": 0.65,
    "sharpness": 0.82,
    "frontal_alignment": 0.91
  },
  "processing_metadata": {
    "model_version": "DeepFace-Emotion-v1.0",
    "inference_time_ms": 245,
    "gpu_used": false
  }
}
```

#### 2. Comparer avec l'émotion cible

```http
POST /api/v1/compare
Content-Type: application/json
X-API-Key: votre-cle-api

{
  "detected_emotion": "joy",
  "detected_confidence": 0.85,
  "detected_landmarks": { ... },
  "target_emotion": "joy",
  "difficulty_level": "easy"
}
```

**Réponse :**
```json
{
  "match_score": 85,
  "is_match": true,
  "similarity_breakdown": {
    "mouth_shape": 0.9,
    "eye_opening": 0.8,
    "eyebrow_position": 0.85
  },
  "feedback_level": "excellent",
  "personalized_tips": ["Parfait ! Continue comme ça !"],
  "difficulty_adjustment": {
    "current_level": "easy",
    "recommended_next": "medium",
    "reason": "Tu réussis très bien ! Essayons un niveau plus difficile."
  }
}
```

#### 3. Générer un feedback

```http
POST /api/v1/feedback
Content-Type: application/json
X-API-Key: votre-cle-api

{
  "match_score": 85,
  "target_emotion": "joy",
  "detected_emotion": "joy",
  "attempt_number": 1,
  "child_age": 8,
  "similarity_breakdown": { ... }
}
```

**Réponse :**
```json
{
  "feedback": {
    "level": "excellent",
    "primary_message": "Super ! Tu as fait un très beau sourire ! 🌟",
    "specific_tips": ["Parfait ! Continue comme ça !"],
    "visual_cue": "green_checkmark",
    "audio_cue": "success_sound.mp3",
    "next_action": "Passe à l'émotion suivante !"
  },
  "adaptive_guidance": {
    "show_demo_video": false,
    "show_mirror_mode": false,
    "simplify_instructions": false
  }
}
```

#### 4. Vérifier la santé

```http
GET /api/v1/health
```

**Réponse :**
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "models_loaded": {
    "face_detector": true,
    "emotion_detector": true,
    "landmark_extractor": true
  },
  "performance": {
    "uptime_seconds": 3600,
    "gpu_enabled": false
  },
  "system": {
    "memory_usage_mb": 512.45,
    "cpu_percent": 15.3
  }
}
```

## 🧪 Tests

Exécuter les tests :

```bash
pytest tests/ -v
```

Avec coverage :

```bash
pytest tests/ --cov=app --cov-report=html
```

## 🐳 Docker

### Build

```bash
docker build -t emotion-api .
```

### Run

```bash
docker run -p 8000:8000 --env-file .env emotion-api
```

## 📁 Structure du projet

```
python-ai-service/
├── app/
│   ├── api/                    # Routes API
│   │   ├── routes/
│   │   │   ├── emotion.py
│   │   │   └── health.py
│   │   └── dependencies.py
│   ├── core/                   # Configuration
│   │   ├── config.py
│   │   ├── security.py
│   │   └── logging.py
│   ├── models/                 # Modèles ML
│   │   ├── face_detector.py
│   │   ├── emotion_detector.py
│   │   ├── landmark_extractor.py
│   │   └── feedback_generator.py
│   ├── schemas/                # Schémas Pydantic
│   │   ├── request.py
│   │   └── response.py
│   ├── services/               # Logique métier
│   │   ├── emotion_analysis.py
│   │   ├── similarity_calculator.py
│   │   └── image_processor.py
│   ├── utils/                  # Utilitaires
│   │   ├── image_utils.py
│   │   ├── validators.py
│   │   └── exceptions.py
│   └── main.py                 # Point d'entrée
├── tests/                      # Tests
├── ml_models/                  # Modèles (gitignore)
├── requirements.txt
├── .env.example
└── README.md
```

## ⚙️ Configuration

Variables d'environnement dans `.env` :

```bash
# API
API_KEY=your-super-secret-api-key-here
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=true

# ML Models
MODEL_CACHE_DIR=./ml_models
EMOTION_MODEL_NAME=Emotion
USE_GPU=false

# Performance
MAX_WORKERS=4
ENABLE_MODEL_CACHE=true

# Logging
LOG_LEVEL=INFO
LOG_FORMAT=json

# Image Processing
MAX_IMAGE_SIZE_MB=5
TARGET_IMAGE_SIZE=224
SUPPORTED_FORMATS=jpg,jpeg,png
```

## 🔧 Dépannage

### Erreur de mémoire avec TensorFlow

Réduire `MAX_WORKERS` et `TARGET_IMAGE_SIZE` dans `.env`

### Modèles lents à charger

Au premier démarrage, DeepFace télécharge les modèles (~100MB). C'est normal.

### GPU non détecté

Installer `tensorflow-gpu` au lieu de `tensorflow` si vous avez un GPU CUDA

## 📝 Licence

Projet éducatif - TSA Support

## 👥 Contact

Pour toute question concernant cette API.
