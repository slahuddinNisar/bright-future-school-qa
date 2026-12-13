
import os
import streamlit as st

from ask_policy import (
    retrieve_chunks,
    generate_answer,
    validate_question,
    SCORE_THRESHOLD
)

# Page configuration
st.set_page_config(
    page_title="Bright Future School Policy Assistant",
    page_icon="📚",
    layout="centered"
)

# Read the API key from Streamlit Cloud Secrets.
# Locally, ask_policy.py can continue using the .env file.
try:
    groq_api_key = st.secrets.get("GROQ_API_KEY")
    if groq_api_key:
        os.environ["GROQ_API_KEY"] = groq_api_key
except Exception:
    pass

# Application heading
st.title("📚 Bright Future School")
st.subheader("School Policy Question-Answering Assistant")

# Important demo warning
st.warning(
    "DEMO ONLY: The school policy documents are generated sample "
    "documents, not official school policies. Do not use this app "
    "to make real school decisions."
)

st.write(
    "Ask a question about the school policies. "
    "Answers are based only on the provided sample documents."
)

# Question input
question = st.text_area(
    "Enter your question:",
    placeholder="For example: What is the school attendance policy?",
    max_chars=1000,
    height=100
)

# Process the question
if st.button("Ask Question", type="primary"):

    is_valid, message = validate_question(question)

    if not is_valid:
        st.error(message)

    else:
        with st.spinner("Searching policy documents..."):

            try:
                results = retrieve_chunks(message)

                if not results or results[0]["score"] < SCORE_THRESHOLD:
                    st.warning(
                        "I could not find reliable information "
                        "about this question in the provided "
                        "school policies."
                    )

                else:
                    answer = generate_answer(message, results)

                    st.subheader("Answer")
                    st.write(answer)

                    st.subheader("Retrieved Sources")

                    for result in results:
                        st.write(
                            f"- **{result['document']}**, "
                            f"Page {result['page']} "
                            f"(Score: {result['score']:.3f})"
                        )

            except Exception as error:
                st.error(
                    "Something went wrong while processing "
                    "your question. Please check the application "
                    "configuration and try again."
                )

                print(f"Application error: {error}")

# Footer
st.divider()

st.caption(
    "Bright Future School QA Demo | "
    "Answers are not official school advice."
)
