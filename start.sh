#!/bin/bash
# Script de démarrage rapide pour l'API

echo "🚀 Démarrage de l'API Reconnaissance d'Émotions Faciales"
echo ""

# Vérifier si .env existe
if [ ! -f .env ]; then
    echo "⚠️  Fichier .env non trouvé. Copie de .env.example..."
    cp .env.example .env
    echo "✅ Fichier .env créé. Veuillez configurer votre API_KEY."
    exit 1
fi

# Vérifier si l'environnement virtuel existe
if [ ! -d "venv" ]; then
    echo "📦 Création de l'environnement virtuel..."
    python -m venv venv
fi

# Activer l'environnement virtuel
echo "🔧 Activation de l'environnement virtuel..."
source venv/bin/activate

# Installer les dépendances
echo "📥 Installation des dépendances..."
pip install -r requirements.txt

# Démarrer l'API
echo ""
echo "✨ Démarrage de l'API..."
echo "📝 Documentation : http://localhost:8000/docs"
echo ""

python app/main.py
