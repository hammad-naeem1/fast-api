# FastAPI Documentation & API Reference

Documentation and examples for a REST API built with **FastAPI** and **Uvicorn**.

## Overview

- **Framework:** FastAPI (Python 3.10+)
- **ASGI Server:** Uvicorn
- **Interactive Docs:** Swagger UI (`/docs`) and ReDoc (`/redoc`)
- **Data Validation:** Pydantic models

## Project Structure

```text
.
├── app/
│   ├── main.py          # FastAPI app instance and router setup
│   ├── api/           # Route modules / endpoints
│   ├── models/        # Pydantic request and response schemas
│   └── core/          # Configuration, dependencies, and settings
├── requirements.txt   # Project dependencies
└── README.md          # Documentation overview