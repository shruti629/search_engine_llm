# Search Engine LLM
# About

search_engine_llm is an experimental project that demonstrates how to combine document retrieval (search) with a large language model to return richer, context-aware answers.  Building an LLM-powered search assistant.

# Features

- Query interface API to ask questions

- Retrieval pipeline search that finds relevant documents

- LLM-based answer generation using retrieved context

- Simple deployment: run locally using Python

# Installation

## 1. Clone the repo:

    git clone https://github.com/shruti629/search_engine_llm.git
    cd search_engine_llm


## 2. Create and activate a virtual environment:

    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS / Linux
    source venv/bin/activate

## 3. Install Python dependencies:

    pip install -r requirements.txt

## 4. Run locally

    python app.py

# Create a .env file in the project root:

    GROQ_API_KEY=YOUR_API_KEY
