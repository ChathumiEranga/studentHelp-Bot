from rag.retriever import retrieve_documents, identify_concern
from chatbot.llm import generate_response


def answer_student_question(question):
    """
    Complete StudentCare AI pipeline:
    Student question -> Ontology -> RAG -> Ollama -> Answer
    """

    # Step 1: Identify the student concern
    concern = identify_concern(question)

    # Step 2: Reject questions outside the supported categories
    if concern is None:
        return {
            "concern": None,
            "sources": [],
            "answer": (
                "I can currently assist with undergraduate "
                "student-support topics such as academic difficulties, "
                "examination stress, time management, university "
                "adjustment and financial concerns. "
                "Please ask a question related to these topics."
            )
        }

    # Step 3: Retrieve relevant knowledge
    retrieved_results = retrieve_documents(question)

    # Step 4: Check whether useful information was retrieved
    if not retrieved_results:
        return {
            "concern": concern,
            "sources": [],
            "answer": (
                "I could not find sufficiently relevant information "
                "in the available knowledge base. Please verify this "
                "information through official university channels."
            )
        }

    # Step 5: Prepare retrieved context
    context = "\n\n".join([
        result["text"] for result in retrieved_results
    ])

    # Step 6: Generate response using Ollama
    answer = generate_response(question, context)

    # Step 7: Collect source information
    sources = list(dict.fromkeys([
        result["source"] for result in retrieved_results
    ]))

    return {
        "concern": concern,
        "sources": sources,
        "answer": answer
    }


if __name__ == "__main__":

    question = "I feel nervous and stressed about my upcoming exams."

    result = answer_student_question(question)

    print("\n========== STUDENTCARE AI ==========")

    print("\nStudent Question:")
    print(question)

    print("\nIdentified Concern:")
    print(result["concern"])

    print("\nRetrieved Sources:")
    for source in result["sources"]:
        print("-", source)

    print("\nStudentCare AI Response:")
    print(result["answer"])