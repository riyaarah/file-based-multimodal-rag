
---

```markdown
# File-Based Multimodal RAG System (Azure OpenAI)

This project implements a **file-based Retrieval-Augmented Generation (RAG) pipeline** that answers user queries strictly using information retrieved from local documents.  
It is designed to demonstrate **grounded LLM responses**, explainability, and modular system design using **Azure OpenAI**.

---

## Features

- **File-based ingestion** (TXT, MD, PDF, Images*)
- Intelligent text chunking with overlap
- Vector-based semantic search
- Grounding guard to prevent hallucinations
- Azure OpenAI (GPT-4o-mini) for generation
- Retrieval evaluation metrics
- Debug logging and observability
- Simple CLI interface

> *Image OCR is supported via Tesseract if available.*

---

## Architecture Overview

```

Documents
↓
Loader
↓
Chunker
↓
Vector Index
↓
Retriever
↓
Grounding Guard
↓
Azure OpenAI (GPT-4o-mini)
↓
Final Answer

```

The system **only generates answers if sufficient grounded context is retrieved**.

---

## Project Structure

```

File-Based Multimodal RAG/
│
├── app.py                      # Main entry point
├── config.py                   # Configuration constants
│
├── ingestion/
│   ├── loader.py               # File loaders (txt, md, pdf, images)
│   ├── chunker.py              # Text chunking logic
│   └── indexer.py              # VectorStore implementation
│
├── retrieval/
│   └── retriever.py            # Semantic retrieval logic
│
├── generation/
│   └── generator.py            # Azure OpenAI generation
│
├── guards/
│   └── grounding.py            # Hallucination prevention
│
├── evaluation/
│   └── basic_eval.py           # Retrieval evaluation metrics
│
├── observability/
│   └── logger.py               # Logging utilities
│
├── sample_data/                # Example documents
│
├── index.pkl                   # Persisted vector index (auto-generated)
└── README.md

````

---

## Setup Instructions

### 1. Create Virtual Environment
```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
````

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Azure OpenAI

Set the following environment variables:

```bash
AZURE_OPENAI_API_KEY=your_key_here
AZURE_OPENAI_ENDPOINT=https://<your-resource>.cognitiveservices.azure.com/
AZURE_OPENAI_API_VERSION=2024-12-01-preview
AZURE_OPENAI_DEPLOYMENT=gpt-4o-mini
```

> **Do not commit API keys to version control**

---

##  Running the Application

```bash
python app.py "Create use cases for user signup" --debug
```

### What happens:

* If no index exists → documents are ingested
* Relevant chunks are retrieved
* Grounding is validated
* Azure OpenAI generates a response **only using retrieved content**

---

##  Example Output

```
LOG: Retrieved Chunks:
sample_data/Signup_Flow.txt | score=0.49
sample_data/PRD_Dashboard.md | score=0.45

### Use Cases for User Signup
- User submits signup form
- Email verification
- Duplicate email handling
- Invalid password handling
```

---

##  Grounding & Safety

If insufficient or low-quality context is retrieved, the system **refuses to generate an answer**, preventing hallucinations.

---

## Evaluation

Basic retrieval evaluation includes:

* Number of retrieved chunks
* Average similarity score

These metrics help validate retrieval quality during debugging.

---

##  Extensibility

The system is modular and can be extended with:

* API layer (FastAPI)
* UI (Streamlit / Gradio)
* Azure embeddings
* Reranking
* Advanced evaluation

---

##  Use Cases

* Requirements understanding from PRDs
* QA generation from documentation
* Internal knowledge assistants
* Safe enterprise RAG pipelines
* Interview / internship / research demonstrations

---

## Author

**Riya Rahim**
BS in Data Science
Focus: NLP, LLMs, RAG systems, AI engineering

---

## Submission Notes

* Fully functional end-to-end pipeline
* No hardcoded secrets
* Deterministic, grounded responses
* Production-style modular design

```

---
