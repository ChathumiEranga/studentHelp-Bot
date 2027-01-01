
import requests


OLLAMA_URL = "http://localhost:11434/api/embeddings"
EMBEDDING_MODEL = "nomic-embed-text"


def generate_embedding(text):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": EMBEDDING_MODEL,
            "prompt": text
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["embedding"]


if __name__ == "__main__":
    vector = generate_embedding(
        "Students can manage examination stress through planning."
    )

    print("Embedding generated successfully.")
    print("Vector dimensions:", len(vector))
    print("First five values:", vector[:5])
