
import streamlit as st

from chatbot.rag_pipeline import answer_student_question


# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="StudentCare AI",
    page_icon="🎓",
    layout="centered"
)


# ---------------------------------
# PAGE HEADER
# ---------------------------------

st.title("🎓 StudentCare AI")
st.subheader("Your Undergraduate Student Support Assistant")

st.write(
    "Ask questions about academic difficulties, examination stress, "
    "time management, university adjustment, financial concerns, "
    "and university support services."
)

st.info(
    "StudentCare AI provides educational guidance. "
    "It is not a replacement for a qualified counsellor."
)


# ---------------------------------
# SESSION STATE
# ---------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------------------------
# DISPLAY CHAT HISTORY
# ---------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ---------------------------------
# STUDENT QUESTION INPUT
# ---------------------------------

question = st.chat_input("Type your question here...")

if question:

    # Display student question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate chatbot response
    with st.chat_message("assistant"):

        with st.spinner("StudentCare AI is thinking..."):

            try:
                result = answer_student_question(question)

                answer = result["answer"]

                st.markdown(answer)

                # Display concern and sources
                with st.expander("View retrieved information"):

                    st.write(
                        "**Identified concern:**",
                        result["concern"] or "Not identified"
                    )

                    st.write("**Knowledge sources:**")

                    if result["sources"]:
                        for source in result["sources"]:
                            st.write(f"- {source}")
                    else:
                        st.write("No matching sources found.")

            except Exception as error:

                answer = (
                    "Sorry, I could not process your question "
                    "at the moment. Please try again."
                )

                st.error(answer)
                print("Application error:", error)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })


# ---------------------------------
# SIDEBAR
# ---------------------------------

with st.sidebar:

    st.header("About StudentCare AI")

    st.write(
        "An ontology-enhanced Retrieval-Augmented Generation "
        "(RAG) chatbot powered by a locally running Ollama model."
    )

    st.divider()

    st.write("**Supported topics**")

    st.write("""
    - Academic difficulties
    - Examination stress
    - Time management
    - University adjustment
    - Financial concerns
    - University support services
    """)

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
