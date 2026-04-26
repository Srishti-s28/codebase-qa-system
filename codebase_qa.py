import os
import ollama

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# 1. Load your code file

loader = TextLoader("codebase_qa.py") 
documents = loader.load()


# 2. Split into chunks

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

docs = splitter.split_documents(documents)

# 3. Create embeddings

embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2",
    model_kwargs={"device": "cpu"}
)


# 4. Create vector DB (FAISS)

vectorstore = FAISS.from_documents(docs, embeddings)


# 5. Query function (RAG)

def ask_question(question):
    relevant_docs = vectorstore.similarity_search(question, k=3)

    context = "\n\n".join([doc.page_content for doc in relevant_docs])

    prompt = f"""
You are a helpful coding assistant.

Use the context below to answer the question.

CONTEXT:
{context}

QUESTION:
{question}

Answer clearly and concisely.
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]



# 6. CLI loop

if __name__ == "__main__":
    print("Codebase QA is ready. Type your question:\n")

    while True:
        q = input(">> ")
        if q.lower() in ["exit", "quit"]:
            break

        answer = ask_question(q)
        print("\n--- ANSWER ---")
        print(answer)
        print("\n")