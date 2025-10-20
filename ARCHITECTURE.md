# Architecture de l'API

## Vue d'ensemble

L'API est construite avec une architecture en couches pour une meilleure séparation des responsabilités et maintenabilité.

```
┌─────────────────────────────────────────┐
│         API Gateway (Node.js)           │
│         (Gestion authentification,      │
│          routing, sessions)             │
└──────────────┬──────────────────────────┘
               │ HTTP/REST
               │ X-API-Key
               ▼
┌─────────────────────────────────────────┐
│     FastAPI Application Layer           │
│  ┌───────────────────────────────────┐  │
│  │  Routes (emotion.py, health.py)   │  │
│  └───────────────┬───────────────────┘  │
│                  │                       │
│  ┌───────────────▼───────────────────┐  │
│  │   Services Layer                  │  │
│  │  - emotion_analysis               │  │
│  │  - similarity_calculator          │  │
│  │  - image_processor                │  │
│  └───────────────┬───────────────────┘  │
│                  │                       │
│  ┌───────────────▼───────────────────┐  │
│  │   Models Layer (ML)               │  │
│  │  - face_detector (MediaPipe)      │  │
│  │  - emotion_detector (DeepFace)    │  │
│  │  - landmark_extractor (MediaPipe) │  │
│  │  - feedback_generator             │  │
│  └───────────────────────────────────┘  │
└─────────────────────────────────────────┘
```

## Couches de l'application

### 1. **API Layer** (`app/api/`)

Gère les requêtes HTTP entrantes et les réponses.

- **Routes** : Définissent les endpoints REST
  - `emotion.py` : `/analyze-emotion`, `/compare`, `/feedback`
  - `health.py` : `/health`
- **Dependencies** : Validation de l'API Key, injection de dépendances
- **Schemas** : Validation des données avec Pydantic
  - `request.py` : Schémas de requêtes
  - `response.py` : Schémas de réponses

### 2. **Services Layer** (`app/services/`)

Logique métier et orchestration des modèles ML.

- **emotion_analysis.py** : Orchestre l'analyse complète
  ```
  Image → Preprocessing → Face Detection → Emotion Recognition → Response
  ```

- **similarity_calculator.py** : Compare émotions détectées avec cibles
  - Calcule les scores de match
  - Génère des conseils personnalisés
  - Suggère ajustements de difficulté

- **image_processor.py** : Prétraitement des images
  - Redimensionnement
  - Amélioration qualité (CLAHE, denoising)
  - Découpage du visage

### 3. **Models Layer** (`app/models/`)

Modèles de Machine Learning et générateurs.

- **face_detector.py** : MediaPipe Face Detection
  - Détecte un visage dans l'image
  - Évalue la qualité (luminosité, netteté, alignement)

- **emotion_detector.py** : DeepFace Emotion Recognition
  - Reconnaît 7 émotions
  - Retourne scores de confiance

- **landmark_extractor.py** : MediaPipe Face Mesh
  - Extrait 468 points faciaux
  - Identifie points clés (yeux, bouche, sourcils)
  - Calcule métriques (ouverture bouche, etc.)

- **feedback_generator.py** : Génération de feedback
  - Messages adaptés à l'âge
  - Guidance adaptative (vidéo, miroir, simplification)

### 4. **Core Layer** (`app/core/`)

Configuration et composants transversaux.

- **config.py** : Gestion de la configuration (Pydantic Settings)
- **security.py** : Validation API Key
- **logging.py** : Configuration des logs

### 5. **Utils Layer** (`app/utils/`)

Fonctions utilitaires réutilisables.

- **image_utils.py** : Conversion base64 ↔ image
- **validators.py** : Validations custom
- **exceptions.py** : Exceptions personnalisées

## Flux de données

### Analyse d'émotion complète

```
┌─────────────┐
│   Client    │
│  (Node.js)  │
└──────┬──────┘
       │ POST /analyze-emotion
       │ {image_base64, target_emotion}
       ▼
┌─────────────────────────────────┐
│  emotion.py (Route)             │
│  1. Validation Pydantic         │
│  2. Vérification API Key        │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│  emotion_analysis.py (Service)  │
│  Orchestration complète         │
└──────┬──────────────────────────┘
       │
       ├──► image_processor.preprocess()
       │    └─► Redimensionnement + Enhancement
       │
       ├──► face_detector.detect()
       │    └─► Détection visage MediaPipe
       │
       ├──► face_detector.assess_quality()
       │    └─► Évaluation qualité
       │
       ├──► landmark_extractor.extract()
       │    └─► Extraction 468 points
       │
       └──► emotion_detector.analyze()
            └─► Reconnaissance émotion DeepFace
                │
                ▼
       ┌─────────────────────────────┐
       │  Réponse JSON               │
       │  - Émotion détectée         │
       │  - Confiance                │
       │  - Landmarks                │
       │  - Qualité visage           │
       │  - Suggestions              │
       └─────────────────────────────┘
```

### Comparaison avec cible

```
Client → compare.py (Route)
          ├─► similarity_calculator.calculate_match_score()
          │    └─► Score 0-100 selon difficulté
          │
          ├─► similarity_calculator.calculate_similarity_breakdown()
          │    └─► Analyse bouche, yeux, sourcils
          │
          └─► similarity_calculator.calculate_difficulty_adjustment()
               └─► Suggère niveau suivant
```

### Génération de feedback

```
Client → feedback.py (Route)
          └─► feedback_generator.generate()
               ├─► Sélection message selon score
               ├─► Adaptation selon âge
               └─► Calcul guidance adaptative
                    (vidéo démo, mode miroir, simplification)
```

## Modèles ML utilisés

### MediaPipe Face Detection
- **Rôle** : Détection rapide de visages
- **Performance** : ~10-20ms par image
- **Configuration** : `model_selection=1` (full range)

### MediaPipe Face Mesh
- **Rôle** : Extraction landmarks faciaux
- **Points** : 468 landmarks 3D
- **Performance** : ~30-50ms par image
- **Usage** : Analyse détaillée pour conseils personnalisés

### DeepFace Emotion
- **Rôle** : Reconnaissance d'émotions
- **Modèle** : CNN pré-entraîné
- **Émotions** : 7 (joy, sad, angry, fear, surprise, disgust, neutral)
- **Performance** : ~200-400ms par image (CPU)
- **Backend** : TensorFlow

## Performance et optimisations

### Chargement des modèles
- Modèles chargés au **startup** (pas de lazy loading)
- Évite latence sur première requête
- Utilise cache en mémoire

### Preprocessing
- Redimensionnement intelligent (garde ratio)
- CLAHE pour améliorer contraste
- Denoising pour réduire bruit

### Parallélisation
- Uvicorn avec workers multiples
- Async/await pour I/O non-bloquant
- FastAPI gère concurrence efficacement

### Caching (future amélioration)
- Cache résultats pour mêmes images
- Cache landmarks pour éviter recalcul
- Redis pour cache distribué

## Sécurité

### Authentification
- API Key dans header `X-API-Key`
- Validation à chaque requête
- Pas de stockage de clés en clair (variables d'env)

### Validation des entrées
- Pydantic pour validation stricte
- Limite taille images (5MB par défaut)
- Validation format base64

### Rate limiting (à implémenter)
- Limiter requêtes par IP/clé
- Utiliser `slowapi` ou middleware custom

## Monitoring

### Logs
- Niveau configurable (DEBUG, INFO, WARNING, ERROR)
- Format JSON pour parsing facile
- Logs des erreurs ML et API

### Métriques (via /health)
- Uptime
- Usage mémoire
- CPU
- État des modèles

### Observabilité (future amélioration)
- Prometheus pour métriques
- Grafana pour dashboards
- Traces distribuées (OpenTelemetry)

## Évolutivité

### Scalabilité horizontale
- Stateless design
- Peut déployer N instances derrière load balancer
- Chaque instance charge ses propres modèles

### GPU support
- Configurable via `USE_GPU=true`
- Nécessite `tensorflow-gpu` et drivers CUDA
- Améliore performance ~3-5x

### Optimisations futures
- ONNX Runtime pour inférence plus rapide
- Quantization des modèles
- Batch processing pour plusieurs images
- WebSocket pour streaming temps réel
