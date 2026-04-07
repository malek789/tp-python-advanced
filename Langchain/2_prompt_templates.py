import os
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate

GROQ_API_KEY = "ta_clé_api_ici"

llm = ChatGroq(
    model="llama3-70b-8192",
    temperature=0.5,
    max_tokens=500,
    api_key=GROQ_API_KEY
)

print("=" * 50)
print("TP2: PROMPT TEMPLATES")
print("=" * 50)

# Exemple 1: Template simple
print("\n📌 Exemple 1: Génération de titres de recettes")
prompt_template = PromptTemplate.from_template(
    "Liste {n} titres de repas pour la cuisine {cuisine} (seulement les noms)."
)

# Méthode 1: format()
prompt = prompt_template.format(n=3, cuisine="italienne")
print(f"Prompt: {prompt}")
response = llm.invoke(prompt)
print(f"Réponse:\n{response.content}")

# Exemple 2: Avec LCEL (LangChain Expression Language)
print("\n📌 Exemple 2: Utilisation du pipe operator (|)")
chain = prompt_template | llm

response = chain.invoke({
    "n": 5,
    "cuisine": "tunisienne"
})
print(f"5 plats tunisiens:\n{response.content}")

# Exemple 3: Template plus complexe
print("\n📌 Exemple 3: Template avec explication")
complex_template = PromptTemplate.from_template(
    """Tu es un expert en {domaine}.

    Question: {question}

    Réponds de manière détaillée mais simple à comprendre.
    Utilise des exemples concrets.

    Réponse:"""
)

chain = complex_template | llm
response = chain.invoke({
    "domaine": "programmation Python",
    "question": "Qu'est-ce qu'une liste en Python et à quoi ça sert?"
})
print(f"Réponse:\n{response.content}")