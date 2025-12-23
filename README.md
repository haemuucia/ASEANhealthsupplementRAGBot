# ASEAN Health Supplement RAG Chatbot

This project is a local Retrieval-Augmented Generation (RAG) chatbot designed to answer questions based strictly on the **ASEAN Guidelines for Health Supplements**.  
The main goal is to build a chatbot that is **useful, factual, and resistant to hallucination**, especially for regulatory and healthcare-related content.

---

## What the Chatbot Can Do

- Answer regulatory questions about health supplements
- Explain differences between food supplements and traditional medicines
- Clarify allowed and prohibited claims
- Retrieve answers directly from the ASEAN guideline document
- Run fully **offline** using local models (no cloud APIs)

---

## Key Features

- 📄 PDF-based knowledge extraction  
- 🧠 Local LLM inference using **Ollama**  
- 🔎 Semantic search with **Chroma vector database**  
- 🧩 Deterministic chunking to avoid duplicate indexing  
- 💬 Simple chat interface built with **Streamlit**  
- 🛑 Prompt constraints to reduce hallucinations  

---

## Tech Stack

- Python
- LangChain
- ChromaDB
- Ollama (local LLM & embeddings)
- Streamlit
- PyPDF

## Project Structure

