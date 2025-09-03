import requests

url = "https://api.openaq.org/v3/sensors/2681/measurements?limit=1000"
params = {
    "city": "Paris",
}
headers = {
    "X-API-Key": "VOTRE_CLE_API"
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    with open("data/raw/openaq_paris.json", "w") as f:
        f.write(response.text)
    print("Fichier téléchargé")
else:
    print("Erreur:", response.status_code, response.text)
