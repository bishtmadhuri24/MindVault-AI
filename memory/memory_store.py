from uuid import uuid4

from vector_db.collections import get_memory_collection
from embeddings.embedding_service import get_embedding_model


def save_memory(text, user_id):

    collection = get_memory_collection()

    embeddings = get_embedding_model()

    vector = embeddings.embed_query(text)

    memory_id = str(uuid4())

    collection.add(
        ids=[memory_id],
        embeddings=[vector],
        documents=[text],
        metadatas=[{"user_id": user_id}]
    )

    print("Memory saved successfully!")
    print("Memory ID:", memory_id)

    return memory_id