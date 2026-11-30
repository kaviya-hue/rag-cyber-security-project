from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from  dotenv import load_dotenv
import os


load_dotenv()
document_loader = PyPDFLoader("document/Cyber_Security.pdf")
document= document_loader.load()
print(len(document))

splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks=splitter.split_documents(document)
print(len(chunks))


embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vector=FAISS.from_documents(
    documents=chunks,
    embedding=embeddings
)

retriever=vector.as_retriever(search_kwargs={"K":2})

llm=ChatGroq(
    api_key=os.environ["GROQ_API_KEY"],
    model="openai/gpt-oss-120b",
    temperature=0
)

question=["what is cyber security?",
          "what are the three principles of CIA?",
          "which country experienced highest number of cyber attack in 2025?"
          ]
for q in question:
    response=retriever.invoke(q)
    context="\n".join(doc.page_content for doc in response)

    prompt=f"""
You are a question-answering assistant for a document.

IMPORTANT RULES:
1. Answer ONLY using the provided context.
2. Do not use your own general knowledge.
3. Do not make assumptions.
4. If the answer is not explicitly available in the context,
   answer exactly: "I don't know...."

Context:
{context}

Question:
{q}

Answer:
"""
    result = llm.invoke(prompt)
    print(f"Question: {q}")
    print(f"Answer: {result.content}")