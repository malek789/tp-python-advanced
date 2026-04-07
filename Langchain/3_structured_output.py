import os
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

GROQ_API_KEY = "ta_clé_api_ici"

llm = ChatGroq(
    model="llama3-70b-8192",
    temperature=0.3,
    max_tokens=500,
    api_key=GROQ_API_KEY
)

print("=" * 50)
print("TP3: STRUCTURED OUTPUT (PYDANTIC)")
print("=" * 50)


# Définir la structure de sortie
class Movie(BaseModel):
    title: str = Field(description="Le titre du film")
    genre: list[str] = Field(description="Le ou les genres du film")
    year: int = Field(description="L'année de sortie du film")
    director: str = Field(description="Le réalisateur du film")
    rating: float = Field(description="Note sur 10", ge=0, le=10)


class Recipe(BaseModel):
    name: str = Field(description="Nom du plat")
    cuisine: str = Field(description="Type de cuisine")
    ingredients: list[str] = Field(description="Liste des ingrédients")
    prep_time_minutes: int = Field(description="Temps de préparation en minutes")


# Créer le parser
movie_parser = PydanticOutputParser(pydantic_object=Movie)
recipe_parser = PydanticOutputParser(pydantic_object=Recipe)

# Template pour les films
movie_template = PromptTemplate(
    template="""Réponds avec une recommandation de film basée sur la requête.

    {format_instructions}

    Requête: {query}
    """,
    input_variables=["query"],
    partial_variables={"format_instructions": movie_parser.get_format_instructions()}
)

# Exemple 1: Film
print("\n📌 Exemple 1: Recommandation de film")
chain = movie_template | llm | movie_parser
response = chain.invoke({"query": "Un film des années 90 avec Nicolas Cage"})
print(f"Titre: {response.title}")
print(f"Genre: {response.genre}")
print(f"Année: {response.year}")
print(f"Réalisateur: {response.director}")
print(f"Note: {response.rating}/10")

# Template pour les recettes
print("\n📌 Exemple 2: Structure pour une recette")
recipe_template = PromptTemplate(
    template="""Donne-moi une recette pour {dish}.

    {format_instructions}
    """,
    input_variables=["dish"],
    partial_variables={"format_instructions": recipe_parser.get_format_instructions()}
)

chain = recipe_template | llm | recipe_parser
response = chain.invoke({"dish": "Couscous tunisien"})
print(f"Plat: {response.name}")
print(f"Cuisine: {response.cuisine}")
print(f"Ingrédients: {', '.join(response.ingredients[:5])}...")
print(f"Temps préparation: {response.prep_time_minutes} min")