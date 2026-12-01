# Website-Based RAG System

## Project Overview
This project is a Website-Based Retrieval-Augmented Generation (RAG) system that extracts information from the BIX IT Academy website and answers user questions based on the extracted website content.

Users can ask multiple questions through the terminal, and the system retrieves relevant information from the website to generate answers using an LLM.

## Website Used
https://www.bixitacademy.com/

## Technologies Used

- **Python** – Programming language.
- **LangChain** – Framework for building RAG applications.
- **LangChain Community** – Provides document loaders and integrations.
- **WebBaseLoader** – Extracts content from websites.
- **LangChain Text Splitters** – Splits website content into smaller chunks.
- **HuggingFace Sentence Transformers** – Generates text embeddings.
- **FAISS** – Stores and retrieves vector embeddings.
- **Groq LLM** – Generates answers to user questions.
- **Python-dotenv** – Manages environment variables.
- **Jupyter Notebook** – Used for experimenting with Python.

## How It Works

1. The system loads content from the BIX IT Academy website using WebBaseLoader.
2. The extracted content is divided into smaller chunks.
3. HuggingFace Embeddings converts the text chunks into vectors.
4. FAISS stores the vectors.
5. The retriever searches for relevant information based on the user's question.
6. Groq LLM generates an answer using the retrieved context.
7. Users can continue asking questions until they type `exit`.

## Features

- Website-based information retrieval.
- Interactive question-and-answer system.
- Supports multiple questions.
- Provides answers based on retrieved website content.
- Allows users to exit using the `exit` command.

## Installation

Install the required packages:

```bash
pip install langchain langchain-community langchain-groq langchain-huggingface langchain-text-splitters faiss-cpu beautifulsoup4 python-dotenv sentence-transformers
```

## Environment Variables

Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_api_key
```

Keep your API key private. Do not upload your `.env` file to GitHub.

## Run the Project

Run
