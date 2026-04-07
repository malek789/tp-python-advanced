import os
from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.agents import Tool, AgentExecutor
from langchain.agents.structured_chat.base import StructuredChatAgent
from langchain.agents import create_structured_chat_agent
from langchain.prompts import PromptTemplate
from langchain.chains import LLMMathChain

GROQ_API_KEY = "ta_clé_api_ici"

llm = ChatGroq(
    model="llama3-70b-8192",
    temperature=0.3,
    max_tokens=1024,
    api_key=GROQ_API_KEY
)

print("="*50)
print("TP4: AI AGENT AVEC OUTILS")
print("="*50)

# Outil 1: Recherche sur internet
print("\n📌 Initialisation des outils...")
search = DuckDuckGoSearchRun()

# Outil 2: Calculatrice
math_prompt = PromptTemplate.from_template(
    "Calcule l'expression suivante et retourne le résultat: {question}"
)
calculator_chain = LLMMathChain.from_llm(llm=llm, prompt=math_prompt, verbose=False)

calculator = Tool(
    name="calculator",
    description="Pour faire des calculs mathématiques. Input doit être une expression mathématique.",
    func=lambda x: calculator_chain.run({"question": str(x)})
)

# Outil 3: Réponse directe (pour les questions simples)
def direct_answer(query):
    """Répond directement sans outils"""
    response = llm.invoke(query)
    return response.content

direct_tool = Tool(
    name="direct_answer",
    description="Pour répondre à des questions générales qui ne nécessitent pas de calcul ou recherche.",
    func=direct_answer
)

# Liste des outils
tools = [
    Tool(
        name="search",
        description="Recherche sur internet pour des informations actuelles, données ou faits.",
        func=search.run
    ),
    calculator,
    direct_tool
]

# Créer l'agent
agent = StructuredChatAgent.from_llm_and_tools(
    llm=llm,
    tools=tools,
    prefix="""Tu es un assistant utile et intelligent. Tu as accès aux outils suivants.
    Utilise-les pour répondre aux questions de l'utilisateur.
    Pour les questions simples qui ne nécessitent ni calcul ni recherche, utilise direct_answer.
    Pour les calculs, utilise calculator.
    Pour les informations actuelles, utilise search.
    """
)

# Executeur de l'agent
agent_executor = AgentExecutor.from_agent_and_tools(
    agent=agent,
    tools=tools,
    verbose=True,  # Pour voir le raisonnement de l'agent
    handle_parsing_errors=True
)

# Tests
questions = [
    "Quelle est la capitale de la Tunisie?",
    "Calcule 125 * 37",
    "Quelle est la population de la France?",
    "Qui a écrit 'Les Misérables'?"
]

for q in questions:
    print(f"\n{'='*50}")
    print(f"❓ Question: {q}")
    print("-"*30)
    try:
        result = agent_executor.invoke({"input": q})
        print(f"✅ Réponse: {result['output']}")
    except Exception as e:
        print(f"❌ Erreur: {e}")