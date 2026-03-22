import chromadb
from rag.embeddings import get_embedding

client = chromadb.Client()
collection = client.get_or_create_collection(name="legal_docs")

def store_chunks(chunks, filename):
    for i, chunk in enumerate(chunks):
        embedding = get_embedding(chunk)

        collection.add(
            documents=[chunk],
            embeddings=[embedding],
            ids=[f"{filename}_{i}"],
            metadatas=[{"source": filename}]
        )