from app.ai.embedding_client import generate_embeddings
from app.ai.semantic_similarity import cosine_similarity

def search_memories(query , memories , top_k = 3):

    if not memories:

        return []

    memory_texts = [
        f"{memory['memory_key']} : {memory['memory_value']} "
        for memory in memories
    ]


    query_vector = generate_embeddings(query)[0]

    memory_vectors = generate_embeddings(memory_texts)

    results = []
    for memory , vector in zip(memories , memory_vectors):

        score = cosine_similarity(query_vector , vector)

        results.append({
            "memory_key" : memory["memory_key"],
            "memory_value" : memory["memory_value"],
            "similarity" : score
        })

        results.sort(
            key = lambda item : item["similarity"],
            reverse = True
        )

        return results[:top_k]

if __name__ == "__main__":

    memories = [
      {
            "memory_key": "monthly_budget",
            "memory_value": "5000 rupees"
        },
        {
            "memory_key": "financial_goal",
            "memory_value": "I want to reduce unnecessary spending."
        },
        {
            "memory_key": "preferred_language",
            "memory_value": "English"
        }  
    ]

    query = "How much money can i spend every month?"

    results = search_memories(query , memories)
    print("\n user query:", query)
    print("\n Retrieved memories:")

    for result in results:
        print("Memory:", result["memory_key"])
        print("Value:", result["memory_value"])
        print("Similarity:", round(result["similarity"], 4))