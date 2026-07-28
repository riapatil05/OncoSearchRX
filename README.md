# OncoSearchRx

**AI-powered Retrieval-Augmented Knowledge System for Oncology Therapeutics**

OncoSearchRx is a Retrieval-Augmented Generation (RAG) application that enables semantic exploration of oncology therapeutics using dense vector search and a locally hosted Large Language Model (LLM).

The system converts a curated oncology drug knowledge base into dense vector embeddings, retrieves the most relevant documents using FAISS, and generates grounded responses using Phi-3 via Ollama.

---

## Features

- Semantic search over oncology drug knowledge
- Retrieval-Augmented Generation (RAG)
- Dense embeddings using BAAI/bge-small-en-v1.5
- FAISS vector database for efficient similarity search
- Local inference using Phi-3 through Ollama
- Streamlit web application
- Explainable responses with retrieved evidence

---

## Architecture

```
                        User Query
                             │
                             ▼
                   Sentence Transformer
                  (bge-small-en-v1.5)
                             │
                             ▼
                    Query Embedding
                             │
                             ▼
                      FAISS Vector Index
                             │
                 Top-K Relevant Documents
                             │
                             ▼
                    Prompt Construction
                             │
                             ▼
                  Phi-3 Mini (Ollama)
                             │
                             ▼
                    Grounded Response
```

---

## Project Structure

```
OncoSearchRx/

│── app.py
│── rag.py
│── config.py
│── requirements.txt
│── README.md
│
├── data/
│   ├── Basic Chatbot Dataset.xlsx
│   ├── knowledge_base.json
│   ├── embeddings.npy
│   ├── drug_vector_index.faiss
│   └── vector_index_config.json
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_create_documents.ipynb
│   ├── 03_create_embeddings.ipynb
│   ├── 04_vector_indexing.ipynb
│   └── 05_chatbot.ipynb
│
├── assets/
└── screenshots/
```

---

## Technology Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| User Interface | Streamlit |
| Embedding Model | BAAI/bge-small-en-v1.5 |
| Vector Database | FAISS |
| Language Model | Phi-3 Mini (Ollama) |
| Data Processing | Pandas, NumPy |
| Knowledge Base | JSON |
| Similarity Search | Inner Product (Normalized Embeddings) |

---

## Workflow

1. Explore and preprocess the raw oncology drug dataset.
2. Convert each drug entry into a natural-language knowledge document.
3. Generate dense vector embeddings using Sentence Transformers.
4. Store embeddings in a FAISS vector index.
5. Retrieve the Top-K most relevant documents for a user query.
6. Build a context-aware prompt.
7. Generate a grounded answer using Phi-3.

---

## Example Questions

- Which drugs target TP53?
- Explain Bendamustine.
- Compare Cisplatin and Carboplatin.
- Which drugs are relevant for melanoma?
- Explain EGFR inhibitors.
- Which pathways are associated with Gefitinib?

---

## Screenshots

### Home

![Home Page] (screenshots/1 - Home Page.png)

---

### Generated Response

![Generated Response] (screenshots/3 - Generated Response.png)

---

### Retrieved Evidence

![Retrieved Evidence] (screenshots/4 - Retrieved Evidence.png)

---

## Installation

### Clone the repository

```bash
git clone https://github.com/<your-username>/OncoSearchRx.git

cd OncoSearchRx
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Install Ollama

Download and install Ollama from:

https://ollama.com

Pull the Phi-3 model:

```bash
ollama pull phi3:mini
```

### Run the application

```bash
streamlit run app.py
```

---

> **Note**
>
> This project uses a locally hosted Phi-3 language model through Ollama.
> Before running the application, ensure that Ollama is installed and the model has been downloaded:
>
> ```bash
> ollama pull phi3:mini
> ```

## Data

This project uses a curated oncology drug knowledge base developed during precision oncology research.

Each knowledge document contains information such as:

- Drug Name
- Functional Drug Class
- Mechanism of Action
- Target Genes
- Cancer Relevance
- Biological Pathways

---

## Future Improvements

- Hybrid retrieval (BM25 + Dense Retrieval)
- Retrieval evaluation metrics (Hit@K, MRR)
- Support for larger LLMs
- Knowledge graph integration
- Multi-turn conversational memory
- Cloud deployment

---

## Disclaimer

This application is intended for research and educational purposes only.

It should not be used for clinical decision making or medical advice.

---

## Author

**Ria Patil**

B.Tech Pharmaceutical Engineering & Technology

Indian Institute of Technology (BHU), Varanasi