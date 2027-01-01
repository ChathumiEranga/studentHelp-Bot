
import json
from pathlib import Path

import numpy as np

from config import SIMILARITY_THRESHOLD
from rag.embeddings import generate_embedding
from ontology.ontology_manager import OntologyManager


INDEX_FILE = (
    Path(__file__).parent.parent
    / "data"
    / "vector_index"
    / "chunks.json"
)

ontology = OntologyManager()


def cosine_similarity(vector_a, vector_b):
    """Calculate cosine similarity between two vectors."""

    a = np.array(vector_a)
    b = np.array(vector_b)

    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    if denominator == 0:
        return 0.0

    return float(np.dot(a, b) / denominator)


def identify_concern(query):
    """
    Identify a student concern using English and Sinhala keywords.
    """

    query = query.lower()

    # 1. Examination Stress
    if any(word in query for word in [
        "exam", "examination", "test", "paper",
        "විභාග", "විභාගය", "විභාග ගැන",
        "විභාගයට", "විභාගවලට"
    ]):
        return "ExamStress"

    # 2. Time Management
    if any(word in query for word in [
        "time management", "manage time", "schedule",
        "procrastination", "deadline",
        "කාලය කළමනාකරණය", "කාලය",
        "කාලසටහන", "වැඩ කල් දැමීම"
    ]):
        return "TimeManagement"

    # 3. Financial Difficulties
    if any(word in query for word in [
        "financial", "money", "tuition", "expenses",
        "afford", "cost", "grant", "scholarship",
        "ආර්ථික", "මුදල්", "වියදම්", "වියදම",
        "ශිෂ්‍යත්ව", "මූල්‍ය", "පවුලේ ආර්ථික"
    ]):
        return "FinancialDifficulty"

    # 4. University Adjustment
    if any(word in query for word in [
        "adjust", "lonely", "homesick", "university life",
        "තනිකම", "තනිකමක්", "විශ්වවිද්‍යාල ජීවිතය",
        "හුරු වීම", "ගෙදර මතක්"
    ]):
        return "UniversityAdjustment"

    # 5. Academic Difficulties
    if any(word in query for word in [
        "study", "academic", "assignment", "coursework",
        "subject", "grades", "lecture",
        "අධ්‍යයන", "පැවරුම්", "විෂය", "දේශන",
        "පාඩම්", "ඉගෙනීම"
    ]):
        return "AcademicDifficulty"

    # 6. University Support Services
    if any(word in query for word in [
        "support service", "university service",
        "counselling service", "help service",
        "උපකාරක සේවා", "විශ්වවිද්‍යාල සේවා",
        "උපදේශන සේවා", "සහාය සේවා"
    ]):
        return "SupportServiceUncertainty"

    return None


def retrieve_documents(query, top_k=5):
    """
    Retrieve relevant documents using:
    1. English/Sinhala concern identification
    2. Ontology-based document filtering
    3. Semantic similarity
    4. Similarity thresholding
    """

    # Step 1: Load vector index
    if not INDEX_FILE.exists():
        raise FileNotFoundError(
            f"Vector index not found: {INDEX_FILE}. "
            "Please build the vector index first."
        )

    with open(INDEX_FILE, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    if not chunks:
        return []

    # Step 2: Identify student concern
    concern_name = identify_concern(query)

    # Step 3: Apply ontology-based filtering
    filtered_chunks = chunks

    if concern_name:
        relevant_sources = ontology.get_guidance_documents(
            concern_name
        )

        if relevant_sources:
            filtered_chunks = [
                chunk for chunk in chunks
                if chunk["source"] in relevant_sources
            ]

    if not filtered_chunks:
        return []

    # Step 4: Generate query embedding
    query_embedding = generate_embedding(query)

    # Step 5: Calculate semantic similarity
    results = []

    for chunk in filtered_chunks:

        score = cosine_similarity(
            query_embedding,
            chunk["embedding"]
        )

        results.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "category": chunk["category"],
            "score": score,
            "ontology_concern": concern_name
        })

    # Step 6: Sort results by similarity
    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    # Step 7: Apply similarity threshold
    relevant_results = [
        result for result in results
        if result["score"] >= SIMILARITY_THRESHOLD
    ]

    return relevant_results[:top_k]


if __name__ == "__main__":

    question = (
        "මගේ පවුලේ ආර්ථික ගැටලු නිසා "
        "විශ්වවිද්‍යාල වියදම් දරාගන්න අමාරුයි"
    )

    results = retrieve_documents(question)

    print("\n========== STUDENTCARE AI RAG TEST ==========")

    print("\nStudent Question:")
    print(question)

    print("\nIdentified Concern:")
    print(identify_concern(question))

    print("\nRetrieved Results:")

    if not results:
        print("No sufficiently relevant documents found.")

    for result in results:
        print("\nSource:", result["source"])
        print("Category:", result["category"])
        print("Similarity:", round(result["score"], 4))
        print("Ontology Concern:", result["ontology_concern"])
        print("Text:", result["text"][:200], "...")
