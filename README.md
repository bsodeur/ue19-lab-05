# ue19-lab-05 – Météo à Liège

Petite application Python 3 qui affiche la **météo actuelle à Liège** en interrogeant
l'API publique et gratuite [Open-Meteo](https://open-meteo.com/) (aucune clé API nécessaire)
avec la librairie [requests](https://requests.readthedocs.io/).

Projet réalisé dans le cadre du laboratoire 5 du cours *Gestion de la sécurité opérationnelle*
(HELMo – Bachelier en Sécurité des systèmes).

## Fonctionnalités

- Envoie une requête HTTP à l'API Open-Meteo
- Affiche la température actuelle (°C) et la vitesse du vent (km/h) à Liège

Exemple de sortie :

```
Météo actuelle à Liège
Température : 6.1 °C
Vent : 14.3 km/h
```

## Structure du dépôt

| Fichier | Rôle |
|---|---|
| `app.py` | Le programme qui interroge l'API |
| `requirements.txt` | Dépendances Python |
| `Dockerfile` | Construction de l'image du conteneur qui exécute `app.py` |
| `.github/workflows/docker-publish.yml` | Pipeline CI/CD : build → scan Trivy → publication sur GitHub Packages |

## Installation et lancement en local

Prérequis : Python 3.

```bash
git clone https://github.com/<votre-utilisateur>/ue19-lab-05.git
cd ue19-lab-05
python -m pip install -r requirements.txt
python app.py
```

## Lancement avec Docker

```bash
docker build -t ue19-lab-05 .
docker run --rm ue19-lab-05
```

Ou avec l'image publiée par la CI :

```bash
docker run --rm ghcr.io/<votre-utilisateur>/ue19-lab-05:latest
```

## Intégration continue (GitHub Actions)

À chaque push sur `main`, le workflow :

1. construit l'image Docker ;
2. la scanne avec Trivy pour détecter les vulnérabilités connues ;
3. publie l'image sur GitHub Packages (`ghcr.io`).
