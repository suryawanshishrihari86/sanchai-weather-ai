# AI Weather Assistant (SanchAI Analytics Internship Task)

## Overview
A minimal web application where users ask weather-related questions in natural language.
The backend uses a LangChain agent powered by OpenRouter LLM to decide when to call a weather tool.

## Tech Stack
- Frontend: React (CDN-based)
- Backend: FastAPI
- LLM Orchestration: LangChain
- LLM Provider: OpenRouter
- Weather API: OpenWeather

## Flow
User Query → FastAPI → LangChain Agent → Weather Tool → LLM Response → UI

## How to Run

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
