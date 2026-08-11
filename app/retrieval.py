from typing import List, Dict, Any

from dotenv import load_dotenv
load_dotenv()

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)


vector_store = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)


# Minimum relevance score required
RETRIEVAL_THRESHOLD = 0.15



def simple_retrieve(
    query: str,
    category: str,
    top_k: int = 3
) -> List[Dict[str, Any]]:


    results = vector_store.similarity_search_with_relevance_scores(
        query,
        k=top_k
    )


    documents = []


    for doc, score in results:

        documents.append(
            {
                "id": doc.metadata["id"],
                "category": doc.metadata["category"],
                "title": doc.metadata["title"],
                "content": doc.page_content,
                "score": round(float(score), 4)
            }
        )


    # Check best document confidence

    if documents:

        best_score = documents[0]["score"]

        if best_score < RETRIEVAL_THRESHOLD:

            return []


    return documents