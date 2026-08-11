from dotenv import load_dotenv
load_dotenv()

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.vectorstores.utils import DistanceStrategy
from langchain_core.documents import Document

from app.knowledge_base import knowledge_base


documents = []


for doc in knowledge_base:

    documents.append(
        Document(
            page_content=doc["content"],
            metadata={
                "id": doc["id"],
                "category": doc["category"],
                "title": doc["title"]
            }
        )
    )


embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)


vector_store = FAISS.from_documents(
    documents,
    embeddings,
    distance_strategy=DistanceStrategy.COSINE
)


vector_store.save_local(
    "faiss_index"
)


print("FAISS cosine index created successfully!")