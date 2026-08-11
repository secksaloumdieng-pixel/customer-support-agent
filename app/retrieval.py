from typing import List, Dict, Any

from app.knowledge_base import knowledge_base


def simple_retrieve(
    query: str,
    category: str,
    top_k: int = 3
) -> List[Dict[str, Any]]:

    query_words = set(query.lower().split())

    scored_docs = []

    for doc in knowledge_base:

        doc_text = f"{doc['title']} {doc['content']}".lower()
        doc_words = set(doc_text.split())

        overlap = len(query_words & doc_words)

        category_bonus = 2 if doc["category"] == category else 0

        score = overlap + category_bonus

        scored_docs.append((score, doc))

    scored_docs.sort(key=lambda x: x[0], reverse=True)

    return [doc for score, doc in scored_docs[:top_k]]