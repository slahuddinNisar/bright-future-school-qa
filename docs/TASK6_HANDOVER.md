# Bright Future School QA Assistant – Project Handover

## 1. Project Overview

The Bright Future School Policy Assistant is a document-based question-answering application developed for demonstration purposes.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant passages from school policy documents and generate answers based on those passages.

**Live Application:**  
https://bright-future-school-appgit-bgf4yawkhhhs6iqbd8d2y3.streamlit.app/

**GitHub Repository:**  
https://github.com/slahuddinNisar/bright-future-school-qa

## 2. Technologies Used

- Python
- Streamlit
- Sentence Transformers
- all-MiniLM-L6-v2 embedding model
- Groq API
- PyPDF
- NumPy
- Git and GitHub

## 3. Project Setup

To run the project locally:

1. Clone the GitHub repository.
2. Create and activate a Python virtual environment.
3. Install the dependencies using:

```powershell
pip install -r requirements.txt
```

4. Create a `.env` file in the project root and add:

```text
GROQ_API_KEY=your_groq_api_key
```

5. Build the document chunks:

```powershell
python scripts/build_chunks.py
```

6. Build the embeddings:

```powershell
python scripts/build_embeddings.py
```

7. Run the web application:

```powershell
python -m streamlit run scripts/app.py
```

The Groq API key must remain private and must never be committed to GitHub.

For cloud deployment, configure the key through Streamlit Community Cloud Secrets.

## 4. Evaluation Results

The fixed evaluation dataset contains 30 questions:

- 22 answerable questions
- 8 unanswerable questions

The recorded baseline evaluation achieved:

| Metric | Result |
|---|---:|
| Answer accuracy | 100% |
| Source accuracy | 100% |
| Refusal accuracy | 100% |

These are project-specific approximate evaluation results, not guarantees of real-world accuracy.

The evaluation checks use keyword overlap and expected document/page retrieval rather than a complete independent assessment of every generated answer and citation.

## 5. Cost and Performance Optimization

The retrieval configuration was optimized by reducing Top-K from 3 to 2.

Recorded results:

- Average input tokens decreased by approximately 19.8%.
- Average total tokens decreased by approximately 16.6%.
- Average API latency increased by approximately 0.081 seconds.
- Optimized source accuracy decreased from 100% to 95.45%.
- Answer accuracy and refusal accuracy remained at 100%.

The optimization reduced token usage but introduced a small source-retrieval accuracy trade-off.

See `docs/TASK4_COST_DECISION.md` for details.

## 6. Security Review

Security measures include:

- Input validation.
- Maximum question length of 1,000 characters.
- Rejection of invalid and control-character inputs.
- Instructions to treat retrieved document content as untrusted evidence.
- Instructions to answer only from retrieved policy information.
- API key protection through environment variables and Streamlit Secrets.
- `.env` excluded from Git tracking.

The security review identified some partial-pass results, particularly around prompt-injection testing.

See `docs/TASK5_SECURITY_REVIEW.md` for the full review.

## 7. Application Limitations

- The application uses generated sample school policies, not official school documents.
- It only answers questions using information retrieved from the provided sample documents.
- It may produce incomplete or inaccurate answers.
- Evaluation results are approximate and based on a small fixed dataset.
- Prompt-injection resistance is not guaranteed.
- Internet access is required for external model and embedding downloads when not already cached.
- The application is a demonstration and is not approved for real school operations.

## 8. What the Application Must Not Be Used For

This application must not be used to:

- Make real student disciplinary decisions.
- Make safeguarding or child-protection decisions.
- Make admissions or fee decisions.
- Make legal or official school policy decisions.
- Process sensitive student or staff information.

All important decisions must be made by authorized school personnel using verified official policies.

## 9. Final Deliverables

- GitHub source code repository.
- Sample school policy documents.
- Document chunking and embedding scripts.
- Question-answering and retrieval functionality.
- Fixed evaluation dataset and results.
- Cost and performance report.
- Security review.
- Streamlit web application.
- Project README and handover document.

---

**Project Status:** Deployed and locally tested.

**Final Reminder:** This is a demonstration application using generated sample policy documents, not an official school decision-making system.