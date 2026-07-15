import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

VECTORSTORE_DIR = "vectorstore"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL = "llama3"

def load_pdfs(pdf_files):
    documents = []
    for pdf_file in pdf_files:
        loader = PyPDFLoader(pdf_file)
        docs = loader.load()
        for doc in docs:
            doc.metadata["source"] = os.path.basename(pdf_file)
        documents.extend(docs)
    return documents

def split_documents(documents, chunk_size=1000, chunk_overlap=200):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        add_start_index=True
    )
    chunks = text_splitter.split_documents(documents)
    return chunks

def create_vectorstore(chunks, vectorstore_path=None):
    if not chunks:
        raise ValueError("No text found in the PDF.")

    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

    index_file = os.path.join(vectorstore_path, "index.faiss") if vectorstore_path else None

    if index_file and os.path.exists(index_file):
        vectorstore = FAISS.load_local(vectorstore_path, embeddings, allow_dangerous_deserialization=True)
        vectorstore.add_documents(chunks)
    else:
        vectorstore = FAISS.from_documents(chunks, embeddings)

    if vectorstore_path:
        vectorstore.save_local(vectorstore_path)

    return vectorstore

def load_vectorstore(vectorstore_path):
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    index_file = os.path.join(vectorstore_path, "index.faiss")
    if os.path.exists(index_file):
        return FAISS.load_local(vectorstore_path, embeddings, allow_dangerous_deserialization=True)
    return None

def get_answer(question, vectorstore):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    docs = retriever.invoke(question)

    context = "\n\n".join([doc.page_content for doc in docs])

    prompt_template = """Use the following context to answer the question. If you cannot find the answer in the context, say "I cannot find the answer in the provided documents."

Context:
{context}

Question: {question}

Answer:"""

    prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])

    llm = OllamaLLM(model=LLM_MODEL)
    chain = prompt | llm | StrOutputParser()
    answer = chain.invoke({"context": context, "question": question})

    sources = []
    for doc in docs:
        sources.append({
            "content": doc.page_content[:200] + "...",
            "source": doc.metadata.get("source", "Unknown"),
            "page": doc.metadata.get("page", "Unknown")
        })

    return {
        "answer": answer,
        "sources": sources
    }