# Guide de Démarrage Rapide

## Installation et Configuration

### 1. Copier les variables d'environnement
```bash
# Windows
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

### 2. Éditer le fichier .env
Ouvrez `.env` et configurez au minimum :
```
API_KEY=votre-cle-secrete-unique-ici
```

### 3. Utiliser le script de démarrage

**Windows :**
```bash
start.bat
```

**Linux/Mac :**
```bash
chmod +x start.sh
./start.sh
```

**Ou manuellement :**
```bash
# Créer l'environnement virtuel
python -m venv venv

# Activer (Windows)
venv\Scripts\activate

# Activer (Linux/Mac)
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt

# Démarrer l'API
python app/main.py
```

## Tester l'API

### 1. Accéder à la documentation interactive
Ouvrez votre navigateur : `http://localhost:8000/docs`

### 2. Tester avec curl

**Health check :**
```bash
curl http://localhost:8000/api/v1/health
```

**Analyser une émotion :**
```bash
curl -X POST "http://localhost:8000/api/v1/analyze-emotion" \
  -H "X-API-Key: votre-cle-api" \
  -H "Content-Type: application/json" \
  -d '{
    "image_base64": "votre_image_en_base64",
    "target_emotion": "joy",
    "include_landmarks": true,
    "include_detailed_scores": true
  }'
```

### 3. Tester avec Python

```python
import requests
import base64

# Lire une image et la convertir en base64
with open("test_face.jpg", "rb") as f:
    image_base64 = base64.b64encode(f.read()).decode('utf-8')

# Appeler l'API
response = requests.post(
    "http://localhost:8000/api/v1/analyze-emotion",
    headers={"X-API-Key": "votre-cle-api"},
    json={
        "image_base64": image_base64,
        "target_emotion": "joy",
        "include_landmarks": True,
        "include_detailed_scores": True
    }
)

print(response.json())
```

## Déploiement

### Docker

```bash
# Build
docker build -t emotion-api .

# Run
docker run -p 8000:8000 --env-file .env emotion-api
```

### Production

Pour la production, utilisez plusieurs workers :

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

Ou avec gunicorn :

```bash
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## Dépannage

### Erreur "Module not found"
```bash
pip install -r requirements.txt
```

### Port 8000 déjà utilisé
Modifiez `API_PORT` dans `.env` ou arrêtez l'autre processus :
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -i :8000
kill -9 <PID>
```

### Performances lentes
- Réduisez `TARGET_IMAGE_SIZE` dans `.env`
- Utilisez un GPU en installant `tensorflow-gpu`
- Augmentez `MAX_WORKERS` selon votre CPU

## Intégration avec Node.js Gateway

Votre API Gateway Node.js peut appeler cette API Python :

```javascript
const axios = require('axios');
const FormData = require('form-data');

async function analyzeEmotion(imageBase64, targetEmotion) {
  try {
    const response = await axios.post(
      'http://localhost:8000/api/v1/analyze-emotion',
      {
        image_base64: imageBase64,
        target_emotion: targetEmotion,
        include_landmarks: true,
        include_detailed_scores: true
      },
      {
        headers: {
          'X-API-Key': process.env.PYTHON_API_KEY,
          'Content-Type': 'application/json'
        }
      }
    );
    
    return response.data;
  } catch (error) {
    console.error('Error calling Python API:', error);
    throw error;
  }
}
```

## Support

Pour toute question, consultez :
- Documentation complète : `/docs`
- README principal : `README.md`
- Fichier de spécifications : `projet.md`
