import sys

import requests

# Adresse de l'API publique Open-Meteo (gratuite, sans clé)
# On demande la météo actuelle à Liège (latitude 50.63, longitude 5.57)
URL = "https://api.open-meteo.com/v1/forecast"
PARAMS = {
    "latitude": 50.63,
    "longitude": 5.57,
    "current": "temperature_2m,wind_speed_10m",
}

try:
    # 1. Envoyer la requête à l'API
    response = requests.get(URL, params=PARAMS, timeout=10)

    # 2. Transformer la réponse JSON en dictionnaire Python
    data = response.json()

    # 3. Afficher les informations
    meteo = data["current"]
    print("Météo actuelle à Liège")
    print("Température :", meteo["temperature_2m"], "°C")
    print("Vent :", meteo["wind_speed_10m"], "km/h")
except Exception as erreur:
    print("Erreur :", erreur)

# Garder la fenêtre ouverte seulement si quelqu'un lance le programme à la main
# (dans Docker, il n'y a pas de clavier, donc on ne bloque pas)
if sys.stdin and sys.stdin.isatty():
    input("\nAppuie sur Entrée pour fermer...")