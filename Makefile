.PHONY: help install run test clean docker-build docker-run docker-stop

# Variables
PYTHON := python
PIP := pip
VENV := venv
PORT := 8000

help:
	@echo "Commandes disponibles:"
	@echo "  make install       - Installer les dependances"
	@echo "  make run          - Demarrer l'API en mode dev"
	@echo "  make test         - Executer les tests"
	@echo "  make test-cov     - Tests avec couverture"
	@echo "  make clean        - Nettoyer les fichiers temporaires"
	@echo "  make docker-build - Build l'image Docker"
	@echo "  make docker-run   - Lancer avec Docker Compose"
	@echo "  make docker-stop  - Arreter les containers"
	@echo "  make lint         - Verifier le code (flake8)"
	@echo "  make format       - Formater le code (black)"

install:
	@echo "Creation environnement virtuel..."
	$(PYTHON) -m venv $(VENV)
	@echo "Installation des dependances..."
	./$(VENV)/Scripts/pip install -r requirements.txt
	@echo "Installation terminee!"

run:
	@echo "Demarrage de l'API..."
	./$(VENV)/Scripts/python app/main.py

test:
	@echo "Execution des tests..."
	./$(VENV)/Scripts/pytest tests/ -v

test-cov:
	@echo "Execution des tests avec couverture..."
	./$(VENV)/Scripts/pytest tests/ --cov=app --cov-report=html --cov-report=term
	@echo "Rapport de couverture genere dans htmlcov/"

clean:
	@echo "Nettoyage..."
	@if exist __pycache__ rd /s /q __pycache__
	@if exist .pytest_cache rd /s /q .pytest_cache
	@if exist htmlcov rd /s /q htmlcov
	@if exist .coverage del .coverage
	@for /d /r . %%d in (__pycache__) do @if exist "%%d" rd /s /q "%%d"
	@for /d /r . %%d in (*.egg-info) do @if exist "%%d" rd /s /q "%%d"
	@echo "Nettoyage termine!"

docker-build:
	@echo "Build de l'image Docker..."
	docker build -t emotion-api:latest .

docker-run:
	@echo "Demarrage avec Docker Compose..."
	docker-compose up -d
	@echo "API disponible sur http://localhost:$(PORT)"

docker-stop:
	@echo "Arret des containers..."
	docker-compose down

docker-logs:
	docker-compose logs -f emotion-api

lint:
	@echo "Verification du code..."
	./$(VENV)/Scripts/flake8 app/ --max-line-length=100 --ignore=E501,W503

format:
	@echo "Formatage du code..."
	./$(VENV)/Scripts/black app/ tests/

dev-setup:
	@echo "Configuration environnement de dev..."
	@if not exist .env copy .env.example .env
	@echo "Fichier .env cree. Editez-le avant de continuer."
