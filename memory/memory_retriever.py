from vector_db.collections import get_memory_collection
from embeddings.embedding_service import get_embedding_model


def search_memories(query, user_id, limit=3):

    collection = get_memory_collection()

    embeddings = get_embedding_model()

    query_vector = embeddings.embed_query(query)

    results = collection.query(
        query_embeddings=[query_vector],
        n_results=limit,
        where={"user_id": user_id}
    )

    memories = results["documents"][0]

    return memories