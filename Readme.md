# AI Powered Mental Health Chatbot

An AI-powered mental health support chatbot built with FastAPI, LangChain, LlamaIndex, and a simple web-based frontend. The application supports:

- General conversational chat with memory for each session
- Document-based Q&A using a knowledge base from the data folder
- Basic crisis detection and safety guidance
- Chat logging to CSV for review
- A lightweight web UI for interaction

## Features

- Empathetic conversational assistant for supportive dialogue
- Session-based chat history using in-memory history per session ID
- RAG-style knowledge search from local documents in the data folder
- Crisis keyword detection with a safety response
- Logging of chats to Chat_log.csv
- CORS-enabled FastAPI backend for frontend integration

## Tech Stack

- Python
- FastAPI
- LangChain
- LlamaIndex
- Mistral AI
- HTML/CSS/JavaScript

## Project Structure

- main.py - FastAPI backend entry point
- chat_engine.py - General chat response generation
- doc_engine.py - Document-based retrieval using LlamaIndex
- crisis.py - Crisis keyword detection and safety message
- model.py - Pydantic request model
- logger.py - CSV chat logging
- chatbot_UI/ - Frontend files
- data/ - Knowledge base documents
- requirements.txt - Python dependencies

## Prerequisites

- Python 3.10+
- A Mistral API key

## Setup

1. Create and activate a virtual environment
   ```bash
   python -m venv myenv
   myenv\Scripts\activate
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Create a .env file in the project root and add your API key
   ```env
   MISTRAL_API_KEY=your_mistral_api_key_here
   ```

## Run the Application

Start the backend server:

```bash
uvicorn main:app --reload
```

The API will be available at:

- http://127.0.0.1:8000

Open the frontend by loading the HTML file in the browser:

- chatbot_UI/index.html

## API Endpoints

- GET / - Welcome message
- POST /chat - General chat conversation
- POST /doc_chat - Ask questions based on the loaded documents

## Example Usage

You can test the API with curl:

```bash
curl -X POST "http://127.0.0.1:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"session_id":"demo","query":"I am feeling stressed"}'
```

## Important Note

This project is intended for educational and support-oriented use. It is not a substitute for professional mental health care. If a user expresses immediate danger or self-harm intent, the system provides a safety response and encourages contacting emergency services or a trusted support person.

## License

This project is for academic/demo purposes.
