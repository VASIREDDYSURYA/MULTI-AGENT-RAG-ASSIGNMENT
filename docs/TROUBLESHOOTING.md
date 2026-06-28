# TROUBLESHOOTING.md

# Troubleshooting Guide

This document captures the major technical issues encountered during development of the Multi-Agent RAG System and the solutions implemented to resolve them.

Only genuine engineering and architectural issues are documented here. Temporary mistakes during development, editor issues, unsaved files, or incorrect execution commands are intentionally excluded.

---

# 1. Invalid OpenAI API Key During Embedding Generation

## Symptoms

* Embedding generation failed during FAISS index creation.
* Retrieval pipeline could not initialize successfully.
* Vector database creation process stopped immediately.

Example errors:

```text
Invalid API Key provided
AuthenticationError
401 Unauthorized
```

## Root Cause

The original implementation used OpenAI Embedding APIs.

The provided API credentials were either invalid, unavailable, or unsuitable for continued development and testing.

Since embeddings are a core dependency of the retrieval system, the entire RAG pipeline became blocked.

## Resolution

The architecture was redesigned:

* OpenAI inference dependency was removed.
* Groq API was adopted for LLM inference.
* SentenceTransformers local embeddings were introduced for vector generation.
* FAISS indexing was rebuilt using locally generated embeddings.

Final architecture:

```text
Embeddings:
SentenceTransformer (local)

Vector Store:
FAISS

Generation:
Groq Llama 3.1 8B Instant
```

This eliminated external embedding costs while preserving full RAG functionality.

---

# 2. Migration from OpenAI Generation to Groq Inference

## Symptoms

* Existing generation logic depended on OpenAI chat completions.
* Response latency and dependency management became undesirable for the assignment requirements.

## Root Cause

The project originally assumed OpenAI would provide both:

* Embeddings
* Answer generation

After moving embeddings locally, generation still depended on OpenAI unnecessarily.

## Resolution

Generation was migrated to Groq:

```text
Model:
llama-3.1-8b-instant
```

Advantages:

* Lower latency
* Lower operational cost
* Simpler deployment
* Better suitability for assignment environments

The migration required only minimal modifications to the existing prompt pipeline.

---

# 3. FastMCP CallToolResult Object Handling

## Symptoms

Todo responses returned objects such as:

```text
CallToolResult(
    content=[
        TextContent(...)
    ]
)
```

instead of usable task information.

## Root Cause

FastMCP returns structured MCP response objects rather than plain Python primitives.

These objects were directly returned through the API layer.

## Resolution

A response normalization layer was introduced.

MCP responses are now converted into clean Python objects before reaching the API layer.

Example:

Before:

```json
{
  "response": "CallToolResult(...)"
}
```

After:

```json
{
  "tasks": [
    {
      "id": 1,
      "task": "Buy groceries",
      "completed": false
    }
  ]
}
```

---

# 4. Todo List Serialization Problem

## Symptoms

Todo lists appeared as raw JSON strings:

```text
[[1,"Buy groceries",0]]
```

instead of structured task objects.

## Root Cause

FastMCP returned serialized strings instead of Python collections.

These strings were being forwarded directly through the API.

## Resolution

JSON parsing and response transformation were added.

Tasks are now returned as:

```json
[
  {
    "id": 1,
    "task": "Buy groceries",
    "completed": false
  }
]
```

This significantly improved API usability.

---

# 5. Weather Service Returned Numeric Weather Codes

## Symptoms

Weather responses included:

```json
"weather_code": 2
```

which was not meaningful to end users.

## Root Cause

Open-Meteo returns WMO weather codes rather than descriptions.

These codes were being exposed directly.

## Resolution

A weather-code mapping layer was introduced.

Example:

Before:

```json
{
  "weather_code": 2
}
```

After:

```json
{
  "weather_condition": "Partly Cloudy"
}
```

---

# 6. Dynamic Weather Location Support

## Symptoms

Weather endpoint only supported a single hardcoded city.

Example:

```text
Mumbai only
```

## Root Cause

Coordinates were loaded exclusively from configuration variables.

No geocoding functionality existed.

## Resolution

Open-Meteo geocoding integration was introduced.

Supported requests now include:

```text
/weather
/weather?city=Hyderabad
/weather?city=Vijayawada
/weather?city=Delhi
```

If no city is provided:

```text
Mumbai remains the default city.
```

---

# 7. FAISS Index Loading Failures

## Symptoms

Application startup failed when FAISS artifacts were unavailable.

Example:

```text
faq.index not found
faq_metadata.pkl not found
```

## Root Cause

The retrieval layer depends on pre-built vector indices.

Without them, retrieval cannot initialize.

## Resolution

A dedicated index-building utility was introduced:

```text
build_faiss.py
```

This script rebuilds:

* faq.index
* faq_metadata.pkl

whenever the knowledge base changes.

---

# 8. FastAPI Startup Event Deprecation Warning

## Symptoms

Pytest displayed warnings:

```text
on_event is deprecated
```

## Root Cause

FastAPI now recommends lifespan handlers instead of startup events.

## Resolution

No immediate action required.

The current implementation remains fully supported and functional.

Migration to lifespan events is planned for future versions.

---

# Final Outcome

The final system successfully provides:

* JWT Authentication
* RAG Question Answering
* FAISS Retrieval
* Local Embeddings
* Groq LLM Inference
* Dynamic Weather Tool
* MCP Todo Tool
* Protected APIs
* Structured Responses
* Automated Testing
* Production Logging


Final automated verification:

```text
6 tests passed successfully.
```

The application satisfies all assignment requirements while incorporating multiple production-grade improvements beyond the original scope.
