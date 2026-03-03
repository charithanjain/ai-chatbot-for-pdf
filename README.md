# AI Chatbot for PDFs using LLMs and RAG

A **document-based AI question answering system** that allows users to query PDF documents and get factual answers. This project uses **Retrieval-Augmented Generation (RAG)** with **semantic search** and a **local LLM**, and includes a **Flask web application** with an HTML/CSS frontend for user-friendly interaction.

---

## Project Overview

The project enables users to interact with their PDF documents using natural language queries. It retrieves relevant sections from PDFs using **semantic search** and provides accurate answers using an **LLM**, without hallucinations.

Key aspects:

- Incremental database updates for new PDFs
- Extractive QA: answers are strictly based on retrieved content
- Local deployment using **Chroma** vector database and **Ollama LLM**
- Web interface using **Flask**, HTML, and CSS

---

## Features

- Load multiple PDFs from a directory and split them into chunks
- Generate embeddings for each chunk using **Ollama embedding model**
- Store and search chunks in **Chroma vector database**
- Extractive question answering with **Mistral LLM**
- Display answers along with source references
- Flask web interface with query input and answer display
- CLI support for developers

---

## Tech Stack

- **Backend / LLM Integration:** Python, LangChain, Ollama
- **Vector Database:** Chroma
- **Web Framework:** Flask
- **Frontend:** HTML, CSS
- **Document Processing:** PyPDFDirectoryLoader, RecursiveCharacterTextSplitter
- **Deployment:** Local environment

---

## Project Workflow

1. **PDF Loading:** Load PDFs from a directory and extract text along with metadata.
2. **Text Chunking:** Split PDFs into manageable chunks with overlapping context for embeddings.
3. **Embedding Generation:** Convert chunks into semantic vectors using `OllamaEmbeddings`.
4. **Database Storage:** Store embeddings in **Chroma**, allowing incremental updates and avoiding duplicates.
5. **Query Processing:** Accept user queries from CLI or Flask web interface.
6. **Semantic Search:** Retrieve top-k relevant chunks based on query embedding.
7. **Prompt Generation:** Fill a prompt template with retrieved chunks and user query.
8. **Answer Generation:** Use **Mistral LLM** to produce a deterministic, factual answer.
9. **Source Tracking:** Return answer along with source chunk IDs for traceability.
10. **Web Interface:** Display queries and answers through Flask with a responsive frontend.

---

## Screenshots

![Image](/screenshots/image.png)

## Author

### Charitha N Jain

#### Software Engineer
