# AI Weather Assistant – SanchAI Analytics Internship Task

## Overview
This project is a minimal AI-powered weather application built as part of the
SanchAI Analytics Internship Tech Assessment.

Users can ask weather-related questions in natural language, and the system
uses an LLM agent to fetch real-time weather data for any city.

## Tech Stack
- Frontend: React (CDN-based)
- Backend: FastAPI
- LLM Orchestration: LangChain
- LLM Provider: OpenRouter
- Weather API: OpenWeatherMap

## Application Flow
User Query → FastAPI → LangChain Agent → Weather Tool → LLM Response → UI

## How to Run

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
