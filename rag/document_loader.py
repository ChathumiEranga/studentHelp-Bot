
from pathlib import Path


KNOWLEDGE_BASE = Path(__file__).parent.parent / "knowledge_base"


def load_documents():
    documents = []

    for file_path in KNOWLEDGE_BASE.rglob("*.txt"):
        text = file_path.read_text(encoding="utf-8").strip()

        if not text:
            continue

        category = file_path.parent.name

        documents.append({
            "text": text,
            "source": file_path.name,
            "category": category,
            "path": str(file_path)
        })

    return documents


if __name__ == "__main__":
    docs = load_documents()

    print(f"Documents loaded: {len(docs)}")

    for doc in docs:
        print("\nSource:", doc["source"])
        print("Category:", doc["category"])
        print("Text length:", len(doc["text"]))
