from vector_db.chroma_client import get_chroma_client


def get_memory_collection():

    client = get_chroma_client()

    collection = client.get_or_create_collection(
        name="mindvault_memories",
        metadata={"hnsw:space": "cosine"}
    )

    return collection