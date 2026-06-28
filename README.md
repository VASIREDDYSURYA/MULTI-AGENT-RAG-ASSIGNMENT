# Multi-Agent RAG System

## Overview

A production-oriented Multi-Agent Retrieval-Augmented Generation (RAG) backend built using FastAPI, FAISS, Groq LLMs, JWT Authentication, and FastMCP tool integration.

The system combines multiple specialized agents behind a single orchestration layer capable of routing user requests to the appropriate subsystem such as FAQ retrieval, weather information retrieval, or Todo task management.

This project was developed as part of an AI Engineering assignment focusing on modern agentic architectures, RAG pipelines, API design, authentication, external tool integration, and production readiness.

---

## Features

### Multi-Agent Architecture

* Parent Agent orchestration layer
* LLM-based intent classification
* Rule-based fallback classification
* Specialized RAG and Tool agents

### Retrieval-Augmented Generation

* FAISS vector database
* Semantic retrieval using Sentence Transformers
* Context-grounded answer generation using Groq LLMs
* Hallucination prevention through context restriction

### Tool Integrations

* Dynamic weather retrieval
* Support for any city worldwide
* MCP-powered Todo management system
* FastMCP server integration

### Authentication

* JWT-based authentication
* Protected API routes
* User registration and login workflows

### Production Features

* Structured logging
* Error handling and graceful fallbacks
* Automated testing using Pytest
* Modular architecture for future extensibility

---

## System Architecture

```text
User Request
    │
    ▼
Authentication Layer
    │
    ▼
Parent Agent
    │
    ▼
Intent Classifier
 ┌───────────────┬───────────────┐
 ▼               ▼               ▼
RAG Agent    Weather Tool    Todo Tool
 │               │               │
 ▼               ▼               ▼
Final Unified Response
```

---

## Tech Stack

### Backend

* FastAPI
* Uvicorn

### LLM and RAG

* Groq API
* Sentence Transformers
* FAISS

### Authentication

* JWT
* Passlib
* BCrypt

### Tool Integration

* FastMCP
* MCP Protocol

### Testing

* Pytest
* FastAPI TestClient

---

## Project Structure

```text
multi_agent_rag/
│
├── app/
│   ├── agents/
│   ├── api/
│   ├── auth/
│   ├── models/
│   ├── rag/
│   ├── tools/
│   ├── utils/
│   └── main.py
│
├── docs/
├── tests/
├── build_faiss.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd multi_agent_rag
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
JWT_SECRET_KEY=your_secret_key

WEATHER_CITY=Mumbai
WEATHER_LATITUDE=19.0760
WEATHER_LONGITUDE=72.8777

FAISS_INDEX_PATH=data/faiss_index
```

---

## Building the FAISS Index

If rebuilding embeddings:

```bash
python build_faiss.py
```

---

## Running the MCP Todo Server

Start the Todo MCP server:

```bash
python todo_server.py
```

Expected output:

```text
Starting MCP server 'Todo Server'
```

---

## Running the Application

```bash
uvicorn app.main:app --reload
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Running Tests

```bash
pytest
```

Latest test result:

```text
6 passed, 3 warnings in 30.81s
```

---

## API Endpoints

### Authentication

| Method | Endpoint       |
| ------ | -------------- |
| POST   | /auth/register |
| POST   | /auth/login    |

### Chat

| Method | Endpoint |
| ------ | -------- |
| POST   | /chat    |

### Weather

| Method | Endpoint                |
| ------ | ----------------------- |
| GET    | /weather                |
| GET    | /weather?city=Hyderabad |

### Todo

| Method | Endpoint            |
| ------ | ------------------- |
| GET    | /todo/list          |
| POST   | /todo/add           |
| POST   | /todo/complete/{id} |
| DELETE | /todo/delete/{id}   |

---

## Example Requests

### RAG Query

```json
{
    "query": "How do I buy a domain name?"
}
```

### Weather Query

```text
GET /weather?city=Hyderabad
```

### Todo Query

```text
POST /todo/add?task=Finish assignment
```

---

## Future Improvements

* Conversational memory support
* Additional MCP tools
* Streaming LLM responses
* Docker deployment
* Kubernetes deployment
* Monitoring and observability
* Agent analytics and tracing

---

## Author

Developed as part of an AI Engineering assignment focused on multi-agent systems, retrieval-augmented generation, and tool orchestration.
