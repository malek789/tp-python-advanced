import requests

# Ta clé API (valide)
API_KEY = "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"

# Vérification
if not API_KEY.startswith("gsk_"):
    print("❌ Clé invalide! Elle doit commencer par 'gsk_'")
    print(f"Ta clé: {API_KEY[:20]}...")
    exit(1)

print("✅ Clé API valide")
print("🔄 Test de connexion à Groq...\n")

# URL de l'API Groq
url = "https://api.groq.com/openai/v1/chat/completions"

# Headers
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Données de la requête
data = {
    "model": "llama-3.1-70b-versatile",
    "messages": [
        {"role": "user", "content": "Say 'Hello World' in French"}
    ]
}

try:
    # Envoyer la requête
    response = requests.post(url, json=data, headers=headers)

    print(f"Status code: {response.status_code}")

    if response.status_code == 200:
        result = response.json()
        print("\n✅ Succès!")
        print("📝 Réponse:", result["choices"][0]["message"]["content"])
    else:
        print("\n❌ Erreur:")
        print(response.text)

except Exception as e:
    print(f"\n❌ Exception: {e}")