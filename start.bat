@echo off
REM Script de démarrage rapide pour Windows

echo.
echo ========================================
echo  API Reconnaissance d'Emotions Faciales
echo ========================================
echo.

REM Vérifier si .env existe
if not exist .env (
    echo [WARNING] Fichier .env non trouve. Copie de .env.example...
    copy .env.example .env
    echo [OK] Fichier .env cree. Veuillez configurer votre API_KEY.
    pause
    exit /b 1
)

REM Vérifier si l'environnement virtuel existe
if not exist venv (
    echo [INFO] Creation de l'environnement virtuel...
    python -m venv venv
)

REM Activer l'environnement virtuel
echo [INFO] Activation de l'environnement virtuel...
call venv\Scripts\activate.bat

REM Installer les dépendances
echo [INFO] Installation des dependances...
pip install -r requirements.txt

REM Démarrer l'API
echo.
echo [OK] Demarrage de l'API...
echo [INFO] Documentation : http://localhost:8000/docs
echo.

python app\main.py

pause
