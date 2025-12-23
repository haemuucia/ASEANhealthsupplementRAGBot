from langchain.vectorstores.chroma import Chroma
from langchain.schema import Document
from langchain_community.embeddings import OllamaEmbeddings
from langchain.llms import Ollama

CHROMA_PATH = "chroma"

def get_embedding_function():
    return OllamaEmbeddings(model="nomic-embed-text")

def get_db():
    return Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=get_embedding_function()
    )

def query_rag(query_text: str):
    db = get_db()

    results = db.similarity_search_with_score(query_text, k=5)

    if not results:
        return "I could not find relevant information in the document."

    context = "\n\n---\n\n".join(
        [doc.page_content for doc, _score in results]
    )

    prompt = f"""
You are a compliance assistant.
Answer strictly using the context below.
If the answer is not present, say you do not know.

Context:
{context}

Question:
{query_text}
"""

    llm = Ollama(model="deepseek-r1:7b")
    response = llm(prompt)

    return response
