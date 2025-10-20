# 📚 Index de la Documentation - API Émotions TSA

## 🚀 Démarrage Rapide

**Nouveau sur le projet ?** Commencez ici dans cet ordre :

1. **[GETTING_STARTED.md](GETTING_STARTED.md)** ⭐ **COMMENCEZ ICI**
   - Vue d'ensemble du projet
   - Liste de tous les fichiers créés
   - Étapes d'installation (5-10 min)
   - Première exécution

2. **[QUICKSTART.md](QUICKSTART.md)** - Guide de démarrage rapide
   - Installation express
   - Configuration `.env`
   - Premier test de l'API
   - Dépannage courant

3. **[CHEATSHEET.md](CHEATSHEET.md)** - Commandes essentielles
   - Commandes quotidiennes
   - Tests rapides
   - Docker
   - Dépannage express

## 📖 Documentation Complète

### Documentation Principale

- **[README.md](README.md)** - Documentation complète
  - Fonctionnalités détaillées
  - Installation pas à pas
  - Tous les endpoints
  - Configuration avancée
  - Docker & déploiement

- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Architecture technique
  - Vue d'ensemble système
  - Couches de l'application
  - Flux de données
  - Modèles ML utilisés
  - Performance & optimisations
  - Sécurité

- **[SUMMARY.md](SUMMARY.md)** - Récapitulatif complet
  - Statut du projet (100% terminé)
  - Tous les fichiers créés (44 fichiers)
  - Fonctionnalités implémentées
  - Métriques du projet
  - Checklist complète

### Guides Pratiques

- **[EXAMPLES.md](EXAMPLES.md)** - Exemples de code
  - Analyse d'émotion simple
  - Analyse complète avec landmarks
  - Comparaison avec cible
  - Génération de feedback
  - Workflow complet
  - Intégration Node.js

## 🔧 Fichiers Techniques

### Configuration

- **[.env.example](.env.example)** - Template variables d'environnement
- **[requirements.txt](requirements.txt)** - Dépendances Python (15 packages)
- **[pytest.ini](pytest.ini)** - Configuration des tests
- **[Dockerfile](Dockerfile)** - Containerisation
- **[docker-compose.yml](docker-compose.yml)** - Orchestration Docker
- **[Makefile](Makefile)** - Commandes automatisées

### Scripts

- **[start.bat](start.bat)** - Script de démarrage Windows
- **[start.sh](start.sh)** - Script de démarrage Linux/Mac
- **[test_api_manual.py](test_api_manual.py)** - Tests manuels de l'API

## 📂 Structure du Code

### Point d'entrée
- **[app/main.py](app/main.py)** - Application FastAPI principale

### API Routes
- **[app/api/routes/emotion.py](app/api/routes/emotion.py)** - Routes `/analyze-emotion`, `/compare`, `/feedback`
- **[app/api/routes/health.py](app/api/routes/health.py)** - Route `/health`
- **[app/api/dependencies.py](app/api/dependencies.py)** - Validation API Key

### Configuration
- **[app/core/config.py](app/core/config.py)** - Settings Pydantic
- **[app/core/security.py](app/core/security.py)** - Sécurité API Key
- **[app/core/logging.py](app/core/logging.py)** - Configuration logs

### Modèles ML
- **[app/models/face_detector.py](app/models/face_detector.py)** - MediaPipe Face Detection
- **[app/models/emotion_detector.py](app/models/emotion_detector.py)** - DeepFace Emotion
- **[app/models/landmark_extractor.py](app/models/landmark_extractor.py)** - MediaPipe Face Mesh
- **[app/models/feedback_generator.py](app/models/feedback_generator.py)** - Feedback TSA

### Services
- **[app/services/emotion_analysis.py](app/services/emotion_analysis.py)** - Orchestration complète
- **[app/services/similarity_calculator.py](app/services/similarity_calculator.py)** - Calcul similarité
- **[app/services/image_processor.py](app/services/image_processor.py)** - Preprocessing images

### Schémas
- **[app/schemas/request.py](app/schemas/request.py)** - Schémas Pydantic requêtes
- **[app/schemas/response.py](app/schemas/response.py)** - Schémas Pydantic réponses

### Utilitaires
- **[app/utils/image_utils.py](app/utils/image_utils.py)** - Helpers images (base64, resize)
- **[app/utils/validators.py](app/utils/validators.py)** - Validations custom
- **[app/utils/exceptions.py](app/utils/exceptions.py)** - Exceptions personnalisées

### Tests
- **[tests/conftest.py](tests/conftest.py)** - Fixtures pytest
- **[tests/test_face_detector.py](tests/test_face_detector.py)** - Tests détecteur visage
- **[tests/test_emotion_detector.py](tests/test_emotion_detector.py)** - Tests détecteur émotion
- **[tests/test_api_routes.py](tests/test_api_routes.py)** - Tests routes API

## 🎯 Par Cas d'Usage

### Je veux installer et démarrer l'API
1. [GETTING_STARTED.md](GETTING_STARTED.md) - Vue d'ensemble
2. [QUICKSTART.md](QUICKSTART.md) - Installation
3. [CHEATSHEET.md](CHEATSHEET.md) - Commandes

### Je veux comprendre l'architecture
1. [ARCHITECTURE.md](ARCHITECTURE.md) - Architecture détaillée
2. [SUMMARY.md](SUMMARY.md) - Vue d'ensemble
3. Code source dans `app/`

### Je veux utiliser l'API
1. [EXAMPLES.md](EXAMPLES.md) - Exemples de code
2. [README.md](README.md) - Documentation API
3. `http://localhost:8000/docs` - Swagger UI

### Je veux intégrer avec Node.js
1. [EXAMPLES.md](EXAMPLES.md) - Section "Intégration Node.js"
2. [README.md](README.md) - Section "Intégration"

### Je veux déployer en production
1. [README.md](README.md) - Section "Déploiement"
2. [Dockerfile](Dockerfile) - Containerisation
3. [docker-compose.yml](docker-compose.yml) - Orchestration

### Je veux contribuer au code
1. [ARCHITECTURE.md](ARCHITECTURE.md) - Comprendre l'architecture
2. Code source dans `app/`
3. Tests dans `tests/`
4. [CHEATSHEET.md](CHEATSHEET.md) - Commandes de dev

## 📊 Référence des Endpoints

| Endpoint | Méthode | Fichier | Description |
|----------|---------|---------|-------------|
| `/` | GET | [main.py](app/main.py) | Info de base |
| `/docs` | GET | Auto | Documentation Swagger |
| `/api/v1/health` | GET | [health.py](app/api/routes/health.py) | Santé de l'API |
| `/api/v1/analyze-emotion` | POST | [emotion.py](app/api/routes/emotion.py) | Analyser une émotion |
| `/api/v1/compare` | POST | [emotion.py](app/api/routes/emotion.py) | Comparer avec cible |
| `/api/v1/feedback` | POST | [emotion.py](app/api/routes/emotion.py) | Générer feedback |

## 🔍 Index par Thème

### Configuration & Installation
- [.env.example](.env.example) - Variables d'environnement
- [requirements.txt](requirements.txt) - Dépendances
- [QUICKSTART.md](QUICKSTART.md) - Installation
- [start.bat](start.bat) / [start.sh](start.sh) - Scripts

### Documentation
- [README.md](README.md) - Doc complète
- [ARCHITECTURE.md](ARCHITECTURE.md) - Architecture
- [EXAMPLES.md](EXAMPLES.md) - Exemples
- [SUMMARY.md](SUMMARY.md) - Récapitulatif

### Développement
- [app/](app/) - Code source
- [tests/](tests/) - Tests
- [CHEATSHEET.md](CHEATSHEET.md) - Commandes
- [Makefile](Makefile) - Automatisation

### Déploiement
- [Dockerfile](Dockerfile) - Docker image
- [docker-compose.yml](docker-compose.yml) - Orchestration
- [README.md](README.md) - Guide déploiement

### Machine Learning
- [app/models/](app/models/) - Modèles ML
- [ARCHITECTURE.md](ARCHITECTURE.md) - Détails modèles

### API & Intégration
- [EXAMPLES.md](EXAMPLES.md) - Exemples d'appels
- [app/api/routes/](app/api/routes/) - Définition routes
- [app/schemas/](app/schemas/) - Schémas Pydantic

## 🆘 Aide & Support

### Problèmes d'installation ?
→ [QUICKSTART.md](QUICKSTART.md) - Section "Dépannage"

### Erreurs au démarrage ?
→ [CHEATSHEET.md](CHEATSHEET.md) - Section "Dépannage Express"

### Questions sur l'architecture ?
→ [ARCHITECTURE.md](ARCHITECTURE.md) - Architecture complète

### Besoin d'exemples de code ?
→ [EXAMPLES.md](EXAMPLES.md) - Tous les exemples

### Documentation API ?
→ `http://localhost:8000/docs` quand l'API tourne

## 📝 Versions

- **Version actuelle** : 1.0.0
- **Date de création** : Octobre 2025
- **Statut** : Production-ready ✅

## 🎯 Checklist de Démarrage

Pour commencer efficacement, suivez cette checklist :

- [ ] Lire [GETTING_STARTED.md](GETTING_STARTED.md)
- [ ] Copier `.env.example` vers `.env`
- [ ] Modifier `API_KEY` dans `.env`
- [ ] Créer environnement virtuel
- [ ] Installer dépendances (`pip install -r requirements.txt`)
- [ ] Démarrer l'API (`start.bat` ou `python app/main.py`)
- [ ] Ouvrir `http://localhost:8000/docs`
- [ ] Tester avec [test_api_manual.py](test_api_manual.py)
- [ ] Lire [EXAMPLES.md](EXAMPLES.md) pour l'utilisation
- [ ] Intégrer avec votre application Node.js

## 🔗 Liens Rapides

- **Documentation interactive** : http://localhost:8000/docs (quand l'API tourne)
- **Health check** : http://localhost:8000/api/v1/health
- **Spécifications projet** : [../projet.md](../projet.md)

---

💡 **Conseil** : Gardez ce fichier INDEX ouvert comme point de départ pour naviguer dans la documentation !

📚 **Note** : Tous les chemins sont relatifs au dossier `python-ai-service/`
