import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Charger les variables du fichier .env
load_dotenv()

# Vérifier que la clé API existe
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY not found in .env file")

# Initialiser le modèle
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)