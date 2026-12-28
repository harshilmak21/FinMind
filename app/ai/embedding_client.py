import requests

OLLAMA_URL = "http://localhost:11434/api/embed"
MODEL_NAME = "embeddinggemma:latest"


def generate_embeddings(texts):

    if isinstance(texts , str) :

        text = [texts]

    if not texts :
        raise ValueError("Input text cannot be Empty.")

    payload = {
        "model" : MODEL_NAME ,
        "input" : texts
    }

    try : 
        response = requests.post(
            OLLAMA_URL , 
            json = payload, timeout = 120
        )

        response.raise_for_status()

        result = response.json()

        embeddings = result.get("embeddings")

        if not embeddings:

            raise ValueError("No embedddings returned by OLLAMA.")
        return embeddings

    except requests.exceptions.RequestException as error:

        raise RuntimeError(
            f"Embedding generation failed : {error}"
        ) from error

if __name__ == "__main__":

    sentences = [
        "what is my monthly budget ?",
        "How much money can i Spend every month?",
        "what is the capital of France ?"
    ]


    vectors = generate_embeddings(sentences)

    for sentence , vector in zip(sentences , vectors):
        print("\n sentences : " , sentence)
        print("\n vector dimension : " , len(vector))
        print("First 10 values : " , vector[:10])