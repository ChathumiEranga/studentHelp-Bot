
import json
from pathlib import Path

from rag.document_loader import load_documents
from rag.text_chunker import split_into_chunks
from rag.embeddings import generate_embedding

INDEX_PATH = Path(__file__).parent.parent / "data" / "vector_index"
INDEX_PATH.mkdir(parents=True, exist_ok=True)

def build_vector_store():
    documents = load_documents()
    all_chunks = []

    for document in documents:
        chunks = split_into_chunks(document["text"])

        for index, chunk in enumerate(chunks):
            embedding = generate_embedding(chunk)

            all_chunks.append({
                "text": chunk,
                "source": document["source"],
                "category": document["category"],
                "chunk_id": index,
                "embedding": embedding
            })

    output_file = INDEX_PATH / "chunks.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(all_chunks, file, ensure_ascii=False)

    print("Vector store created successfully!")
    print("Total chunks:", len(all_chunks))
    print("Saved to:", output_file)

if __name__ == "__main__":
    build_vector_store()
