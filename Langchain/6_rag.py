import os
from langchain_groq import ChatGroq
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA

GROQ_API_KEY = "ta_clé_api_ci"

llm = ChatGroq(
    model="llama3-70b-8192",
    temperature=0.3,
    max_tokens=500,
    api_key=GROQ_API_KEY
)

print("="*50)
print("TP6: RAG (Retrieval Augmented Generation)")
print("="*50)

# Créer un fichier de connaissance
knowledge_file = "knowledge.txt"
with open(knowledge_file, "w", encoding="utf-8") as f:
    f.write("""
    La Tunisie est un pays d'Afrique du Nord.
    Sa capitale est Tunis.
    La population de la Tunisie est d'environ 12 millions d'habitants.
    Les langues officielles sont l'arabe et le français.
    La monnaie est le dinar tunisien.
    Les plats typiques incluent le couscous, la lablabi et la brik.
    """)

# Charger le document
loader = TextLoader(knowledge_file, encoding="utf-8")
documents = loader.load()

# Diviser le texte
text_splitter = CharacterTextSplitter(chunk_size=200, chunk_overlap=0)
texts = text_splitter.split_documents(documents)

print(f"📄 {len(texts)} segments créés")

# Créer les embeddings et le vector store
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectorstore = FAISS.from_documents(texts, embeddings)

# Créer la chaîne RAG
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=vectorstore.as_retriever()
)

# Poser des questions
questions = [
    "Quelle est la capitale de la Tunisie?",
    "Quelle est la population de la Tunisie?",
    "Quels sont les plats typiques tunisiens?"
]

for q in questions:
    print(f"\n❓ Question: {q}")
    response = qa_chain.invoke({"query": q})
    print(f"✅ Réponse: {response['result']}")

# Nettoyer
os.remove(knowledge_file)