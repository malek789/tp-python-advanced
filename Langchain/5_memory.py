import os
from langchain_groq import ChatGroq
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain

GROQ_API_KEY = "ta_clé_api_ci"

llm = ChatGroq(
    model="llama3-70b-8192",
    temperature=0.7,
    max_tokens=500,
    api_key=GROQ_API_KEY
)

print("="*50)
print("TP5: MEMORY MODULE")
print("="*50)

# Créer la mémoire
memory = ConversationBufferMemory(return_messages=True)

# Créer la conversation avec mémoire
conversation = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=True
)

print("\n📌 Conversation avec mémoire (tape 'quit' pour arrêter)")
print("-"*40)

conversation.run("Bonjour ! Je m'appelle Ahmed.")
conversation.run("J'aime beaucoup la programmation Python.")
conversation.run("Quel est mon nom et quel langage j'aime ?")

print("\n📌 Historique de la conversation:")
print(memory.buffer)

# Exemple avec résumé
print("\n📌 Conversation avec résumé:")
from langchain.memory import ConversationSummaryBufferMemory

summary_memory = ConversationSummaryBufferMemory(
    llm=llm,
    max_token_limit=100,
    return_messages=True
)

conv_summary = ConversationChain(
    llm=llm,
    memory=summary_memory
)

conv_summary.run("Je suis développeur web depuis 5 ans.")
conv_summary.run("Je travaille principalement avec React et Node.js.")
conv_summary.run("Je cherche à apprendre l'IA.")

print("\nRésumé de la conversation:")
print(summary_memory.load_memory_variables({})["history"])