# langchain_tp.py
import os
from langchain_groq import ChatGroq

# === 1. CONFIGURATION API ===
# Méthode 1: Mettre ta clé directement (pour tester)
GROQ_API_KEY = "ta_clé_api_ici"  # Remplace par ta vraie clé

# Méthode 2: Utiliser variable d'environnement (plus sécurisé)
# os.environ["GROQ_API_KEY"] = "ta_clé_api_ici"

# Initialiser le modèle
llm = ChatGroq(
    model="llama3-70b-8192",  # Modèle gratuit et puissant
    temperature=0.3,           # 0 = précis, 1 = créatif
    max_tokens=500,            # Longueur max de la réponse
    api_key=GROQ_API_KEY       # Ta clé API
)

print("✅ Langchain configuré avec succès!")
print(f"📌 Modèle: {llm.model_name}")