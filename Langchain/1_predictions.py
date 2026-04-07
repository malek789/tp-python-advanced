import os
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
# Configuration
GROQ_API_KEY = "ta_clé_api_ici"

llm = ChatGroq(
    model="llama3-70b-8192",
    temperature=0.7,
    max_tokens=500,
    api_key=GROQ_API_KEY
)

print("="*50)
print("TP1: PRÉDICTIONS AVEC LANGCHAIN")
print("="*50)

# Exemple 1: Prédiction simple
print("\n📌 Exemple 1: Question simple")
response = llm.invoke("What are the 7 wonders of the world?")
print(f"Réponse: {response.content[:200]}...")

# Exemple 2: Avec SystemMessage et HumanMessage
print("\n📌 Exemple 2: Avec personnalité (Pirate)")
system_message = SystemMessage(
    content="Tu es un pirate sympathique qui aime partager ses connaissances. "
            "Parle toujours comme un pirate avec des 'Arrr!' et 'Matelot!'. "
            "Ajoute des emojis ☠️🏴‍☠️⚓"
)

human_message = HumanMessage(content="Quels sont les 7 merveilles du monde?")

messages = [system_message, human_message]
response = llm.invoke(messages)
print(f"Réponse du pirate:\n{response.content}")

# Exemple 3: Question en français
print("\n📌 Exemple 3: Question en français")
response = llm.invoke("Explique-moi ce qu'est l'intelligence artificielle en 3 phrases.")
print(f"Réponse:\n{response.content}")