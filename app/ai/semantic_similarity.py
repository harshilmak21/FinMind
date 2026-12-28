import numpy as np

from app.ai.embedding_client import generate_embeddings

def cosine_similarity(vector_a , vector_b):

    vector_a = np.array(vector_a)
    vector_b = np.array(vector_b)

    dot_product = np.dot(vector_a , vector_b)

    norm_a  = np.linalg.norm(vector_a)
    norm_b  = np.linalg.norm(vector_b)

    if norm_a == 0 or norm_b == 0:

        raise ValueError("cannot compare zero vectors.")

    similarity = dot_product / (norm_a * norm_b)

    return float(similarity)


if __name__ == "__main__":

    sentences = [
        "What is my monthly budget?",
        "How much money can I spend every month?",
        "What is the capital of France?"
    ]


    vectors = generate_embeddings(sentences)

    similarity_1 = cosine_similarity(
        vectors[0] , 
        vectors[1]
    )

    similarity_2 = cosine_similarity(
            vectors[0] , 
            vectors[2]
        )
    print("\nSimilarity between sentence 1 and 2:")
    print(similarity_1)

    print("\nSimilarity between sentence 1 and 3:")
    print(similarity_2)
