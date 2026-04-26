# Codebase QA System + Debug Assistant

# Overview

This project is a **dual-purpose AI system** that works as both:

1. **Codebase Question Answering System**
2. **Debugging Assistant for errors and runtime issues**

It allows users to interact with their codebase using natural language and get intelligent AI-generated responses powered by a local LLM.

In simple terms:

> It is a ChatGPT-like assistant for your code that can explain, analyze, and debug it.

# What it does

# Codebase QA Mode

This mode allows you to:

* Ask questions about your codebase
* Understand what files/functions do
* Get explanations of complex logic
* Explore how different parts of the project work

Example questions:

* What does this project do?
* Explain this function
* How does FAISS work here?

# Debug Assistant Mode

This mode helps you debug errors by analyzing stack traces and related code context.

It can:

* Explain Python errors in simple language
* Identify why a bug is happening
* Suggest possible fixes
* Analyze runtime exceptions and tracebacks

Example questions:

* Why am I getting this FileNotFoundError?
* What is wrong with this function?
* How do I fix this import error?

# How it works (Architecture)

# 1. Load Code Files

Reads source code files from your project (e.g., `codebase_qa.py`).

# 2. Split into Chunks

Breaks large code into smaller meaningful sections.

# 3. Convert to Embeddings

Uses `sentence-transformers` to convert code into vector representations.

# 4. Store in Vector Database (FAISS)

Stores embeddings for fast semantic search across code.

# 5. Retrieval + LLM Response

When a question is asked:

* Relevant code chunks are retrieved
* Passed into a local LLM (Ollama - LLaMA3)
* AI generates a final explanation or debug response

# Tech Stack

* Python 
* LangChain 
* FAISS (Vector Database)
* Sentence Transformers (Embeddings)
* Ollama (LLaMA3 local LLM)
* HuggingFace Models

# Installation

# 1. Clone repository

git clone https://github.com/your-username/codebase-qa-system.git
cd codebase-qa-system

# 2. Create virtual environment

python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\\Scripts\\activate   # Windows

# 3. Install dependencies

pip install -r requirements.txt

# If requirements file is not available:

pip install ollama langchain langchain-community sentence-transformers faiss-cpu

# Running the project

# Start Ollama model

ollama run llama3

# Run application

python codebase_qa.py

# Example Usage

Once running:

Codebase QA is ready. Type your question:
>> What does this project do?

It will return an AI-generated explanation based on your code.

# Use Cases

* Understanding large codebases quickly
* Debugging Python errors faster
* Learning unfamiliar projects
* AI-powered code explanation tool
* Developer productivity assistant

# Common Issues

# 1. FileNotFoundError

Make sure file paths exist and are correct.

# 2. LangChain import issues

Use updated imports:

in python file:

from langchain.text_splitters import RecursiveCharacterTextSplitter

# Future Improvements

* Web UI using Streamlit
* Multi-file repository ingestion
* GitHub repo QA support
* Improved debugging memory
* Chat history support

# Summary

This project combines:

**Code understanding (QA system)**
**Error debugging (Debug assistant)**

to create an intelligent developer tool that helps you understand and fix code faster.

# Author

Built as a GenAI learning project using LangChain + LLMs.
