import os

import chromadb


def build_chroma_client():
    chroma_path = os.getenv("CHROMA_PATH")
    if chroma_path:
        return chromadb.PersistentClient(path=chroma_path)

    host = os.getenv("CHROMA_HOST")
    if host:
        port = int(os.getenv("CHROMA_PORT", "8001"))
        return chromadb.HttpClient(host=host, port=port)

    return chromadb.PersistentClient(path="backend/.chroma")


def get_research_collection():
    client = build_chroma_client()
    return client.get_or_create_collection(
        name=os.getenv("CHROMA_COLLECTION_RESEARCH", "research_memory"),
        metadata={"domain": "quant-research"},
    )

