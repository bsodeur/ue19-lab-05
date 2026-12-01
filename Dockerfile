# Image de base officielle, variante "slim" : moins de paquets = moins de vulnérabilités
FROM python:3.13-slim

# Pas de fichiers .pyc, logs affichés immédiatement
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Dépendances d'abord : cette couche reste en cache tant que requirements.txt ne change pas
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Code source
COPY app.py .

# Bonne pratique : ne pas exécuter l'application en root dans le conteneur
RUN useradd --create-home --uid 10001 appuser
USER appuser

ENTRYPOINT ["python", "app.py"]
