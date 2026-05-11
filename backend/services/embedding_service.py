import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS

VECTORSTORE_PATH = os.getenv("VECTORSTORE_PATH", "./vectorstore")

def build_vectorstore(chunks: list[str]):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    vs = FAISS.from_texts(chunks, embedding=embeddings)
    vs.save_local(VECTORSTORE_PATH)

def load_vectorstore():
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    return FAISS.load_local(
        VECTORSTORE_PATH, embeddings, allow_dangerous_deserialization=True
    )