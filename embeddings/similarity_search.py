from sklearn.metrics.pairwise import cosine_similarity

from embeddings.embedding_service import get_embedding_model


def calculate_similarity(text1, text2):

    embeddings = get_embedding_model()

    vector1 = embeddings.embed_query(text1)
    vector2 = embeddings.embed_query(text2)

    score = cosine_similarity(
        [vector1],
        [vector2]
    )[0][0]

    return score


if __name__ == "__main__":

    sentence1 = "I am learning Agentic AI and LangGraph."

    sentence2 = "I am studying AI agents and LangGraph."

    sentence3 = "I love travelling and exploring mountains."

    print("Similarity between Sentence 1 and 2:")
    print(calculate_similarity(sentence1, sentence2))

    print("\nSimilarity between Sentence 1 and 3:")
    print(calculate_similarity(sentence1, sentence3))