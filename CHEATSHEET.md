# 🚀 Commandes Rapides - API Émotions

## ⚡ Démarrage Express (3 étapes)

```powershell
# 1. Configuration
copy .env.example .env
notepad .env  # Modifier API_KEY

# 2. Installation
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# 3. Démarrage
start.bat
# OU
python app\main.py
```

## 📝 Commandes Quotidiennes

### Activer l'environnement
```powershell
venv\Scripts\activate
```

### Démarrer l'API
```powershell
# Mode dev (auto-reload)
python app\main.py

# OU avec uvicorn directement
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Mode production (4 workers)
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Tests
```powershell
# Tous les tests
pytest tests/ -v

# Avec couverture
pytest tests/ --cov=app --cov-report=html

# Test manuel
python test_api_manual.py
```

## 🐳 Docker

```powershell
# Build image
docker build -t emotion-api .

# Run container
docker run -p 8000:8000 --env-file .env emotion-api

# Docker Compose
docker-compose up -d          # Démarrer
docker-compose logs -f        # Voir logs
docker-compose down           # Arrêter
```

## 🔍 Vérifications

### Health Check
```powershell
curl http://localhost:8000/api/v1/health
```

### Documentation
- Swagger UI : http://localhost:8000/docs
- ReDoc : http://localhost:8000/redoc

## 🧹 Nettoyage

```powershell
# Supprimer cache Python
Get-ChildItem -Path . -Recurse -Filter "__pycache__" | Remove-Item -Recurse -Force
Get-ChildItem -Path . -Recurse -Filter "*.pyc" | Remove-Item -Force

# OU avec make
make clean
```

## 🔧 Dépannage Express

### Port 8000 occupé
```powershell
# Trouver le processus
netstat -ano | findstr :8000

# Tuer le processus
taskkill /PID <PID> /F
```

### Réinstaller les dépendances
```powershell
pip install --upgrade -r requirements.txt
```

### Problème avec .env
```powershell
# Vérifier que .env existe
if (!(Test-Path .env)) { copy .env.example .env }

# Vérifier le contenu
cat .env
```

## 📊 Tests API avec curl

### Avec API Key
```powershell
$API_KEY = "your-super-secret-api-key-here"

# Health
curl -H "X-API-Key: $API_KEY" http://localhost:8000/api/v1/health

# Analyze (nécessite vraie image base64)
curl -X POST "http://localhost:8000/api/v1/analyze-emotion" `
  -H "X-API-Key: $API_KEY" `
  -H "Content-Type: application/json" `
  -d '{\"image_base64\":\"...\",\"target_emotion\":\"joy\"}'
```

## 🎯 Workflow Typique

```powershell
# 1. Démarrer
venv\Scripts\activate
python app\main.py

# 2. Développer
# Modifier le code (auto-reload actif)

# 3. Tester
pytest tests/ -v

# 4. Vérifier
python test_api_manual.py

# 5. Commit
git add .
git commit -m "feat: nouvelle fonctionnalité"
```

## 📦 Mise à jour des dépendances

```powershell
# Voir les packages obsolètes
pip list --outdated

# Mettre à jour un package
pip install --upgrade <package>

# Mettre à jour requirements.txt
pip freeze > requirements.txt
```

## 🚀 Déploiement Production

```powershell
# 1. Build Docker
docker build -t emotion-api:1.0.0 .

# 2. Tag pour registry
docker tag emotion-api:1.0.0 registry.example.com/emotion-api:1.0.0

# 3. Push
docker push registry.example.com/emotion-api:1.0.0

# 4. Deploy
docker-compose -f docker-compose.prod.yml up -d
```

## 💡 Astuces

### Voir logs en temps réel
```powershell
# API locale
Get-Content app.log -Wait

# Docker
docker-compose logs -f emotion-api
```

### Variable d'environnement temporaire
```powershell
$env:LOG_LEVEL="DEBUG"
python app\main.py
```

### Benchmark performance
```powershell
# Avec Apache Bench
ab -n 100 -c 10 http://localhost:8000/api/v1/health
```

## 🎓 Commandes Make (si make installé)

```powershell
make help          # Aide
make install       # Installer
make run           # Démarrer
make test          # Tests
make test-cov      # Tests + couverture
make clean         # Nettoyer
make docker-build  # Build Docker
make docker-run    # Run Docker
```

## 📞 Aide Rapide

| Problème | Solution |
|----------|----------|
| Import errors | `pip install -r requirements.txt` |
| Port occupé | `taskkill /PID <PID> /F` |
| Modèles lents | Normal au 1er démarrage (téléchargement) |
| Tests échouent | Vérifier que l'API ne tourne pas |
| .env manquant | `copy .env.example .env` |

## 🔗 Liens Utiles

- Documentation : http://localhost:8000/docs
- Health : http://localhost:8000/api/v1/health
- Root : http://localhost:8000/

---

💡 **Astuce** : Gardez ce fichier ouvert dans un onglet pour référence rapide !
