
import requests

from config import OLLAMA_BASE_URL, LLM_MODEL


def generate_response(question, context):
    """
    Generate a student-support response using the
    retrieved knowledge context and local Ollama model.
    """

    # Detect Sinhala characters
    sinhala_detected = any(
        "\u0D80" <= char <= "\u0DFF"
        for char in question
    )

    if sinhala_detected:
        language_instruction = """
LANGUAGE REQUIREMENT:
- Answer entirely in simple, natural Sinhala.
- Use Sinhala script.
- Keep common technical terms in English when necessary.
- Do not switch to English sentences.
"""
    else:
        language_instruction = """
LANGUAGE REQUIREMENT:
- Answer entirely in clear, simple English.
- Do not switch to Sinhala.
"""

    prompt = f"""
You are StudentCare AI, a supportive educational
guidance chatbot for undergraduate students.

{language_instruction}

IMPORTANT RULES:

1. Be kind, respectful, supportive and non-judgmental.

2. Use the RETRIEVED KNOWLEDGE CONTEXT as the main
   source of information for university-related answers.

3. Do not invent or assume:
   - University policies or procedures.
   - Counselling services or support resources.
   - Website links, phone numbers or email addresses.
   - Scholarships, financial grants or eligibility rules.
   - Statistics, numbers or specific facts.

4. Do not add specific recommendations or factual claims
   that are not supported by the retrieved context.

5. Never include placeholder text such as:
   "[Insert university link here]".

6. If the retrieved context does not contain enough
   information, clearly tell the student that the
   available information is insufficient.

7. Do not pretend to be a human counsellor, doctor
   or mental health professional.

8. If the student describes serious emotional distress,
   encourage them to seek support from a trusted person
   or an appropriate qualified professional.
   Do not invent local emergency contacts or services.

9. Keep the answer focused on the student's question.
   Avoid unnecessary repetition and overly long answers.

10. Distinguish general educational guidance from
    verified university-specific information.

STUDENT QUESTION:
{question}

RETRIEVED KNOWLEDGE CONTEXT:
{context}

Now provide a clear, relevant and supportive answer.
Follow every rule and the language requirement.
"""

    response = requests.post(
        f"{OLLAMA_BASE_URL}/api/generate",
        json={
            "model": LLM_MODEL,
            "prompt": prompt,
            "stream": False
        },
        timeout=(10, 600)
    )

    response.raise_for_status()

    result = response.json()

    return result["response"].strip()


if __name__ == "__main__":

    test_questions = [
        "How can I manage examination stress?",
        "විභාග ආතතිය කළමනාකරණය කරගන්නේ කොහොමද?"
    ]

    test_context = """
    Students can manage examination stress by creating a study plan,
    taking regular breaks, getting sufficient sleep and practising
    relaxation techniques.
    """

    for test_question in test_questions:

        answer = generate_response(test_question, test_context)

        print("\nStudent Question:")
        print(test_question)

        print("\nStudentCare AI Response:")
        print(answer)

        print("\n" + "=" * 50)
