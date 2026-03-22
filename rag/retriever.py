from rag.vectordb import collection
from rag.embeddings import get_embedding

def retrieve(query, k=5):
    query_emb = get_embedding(query)

    results = collection.query(
        query_embeddings=[query_emb],
        n_results=k
    )

    return results["documents"][0]