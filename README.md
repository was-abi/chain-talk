# LangChain Chatbot Application: LLM Lab - Zoltar's Advice & Plot Twists

A FastAPI backend using LangServe with LangChain chains powered by Google's Gemini and OpenRouter models. Includes a Streamlit frontend for generating plot twists and receiving Zoltar's oracle advice.

## Project Overview

FastAPI backend (`api/app.py`) exposes two LangServe endpoints: plot twists using OpenRouter's Grok and oracle advice using Gemini. Streamlit frontend (`api/client.py`) provides an interactive UI titled "LLM Lab: Zoltars' Advice & Plot Twists".

## Key Features & Functionality

- **API Server (`api/app.py`)**:
  - FastAPI with LangServe.
  - `/plot-twist`: Generates surprising plot twists for story setups using OpenRouter (x-ai/grok-4.1-fast:free).
  - `/advice-oracle`: Provides quirky, helpful advice and a 'Lucky Word' as Zoltar the oracle using Gemini (gemini-2.5-flash).
- **Streamlit Frontend (`api/client.py`)**:
  - UI with inputs for story setup (plot twist) and situation (Zoltar advice).
  - Calls backend endpoints and displays results.
- **Simple Entry Point (`main.py`)**:
  - Prints "Hello from langchain-chatbot!".

## Technologies Used

- **Python**: Core language.
- **LangChain**: `ChatPromptTemplate`, `ChatOpenAI` (OpenRouter), `ChatGoogleGenerativeAI` (Gemini), chains (`|` operator), `StrOutputParser` (implicit).
- **FastAPI & LangServe**: Backend API and chain serving.
- **Streamlit**: Frontend UI.
- **Uvicorn**: ASGI server.
- **OpenRouter**: Access to Grok model.
- **Google AI (Gemini API)**: Gemini 2.5-flash.
- **python-dotenv**: Environment variables.
- **uv**: Package manager (`pyproject.toml`, `uv.lock`).

## Prerequisites

- Python 3.13+.
- `uv` (recommended) or `pip`.
- API keys:
  - `OPENROUTER_API_KEY`
  - `GEMINI_API_KEY`

## Setup and Installation

1. **Clone**:
   ```bash
   git clone <your-repository-url>
   cd Langchain_Chatbot
   ```

2. **.env** (root):
   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

3. **Install**:
   ```bash
   uv pip install -e .
   ```
   or
   ```bash
   pip install -r requirements.txt
   ```

## Running the Project

### API Server
```bash
uv run uvicorn api.app:app --reload
```
Access:
- Server: http://localhost:8000
- Docs: http://localhost:8000/docs
- `/plot-twist` playground: http://localhost:8000/plot-twist/playground
- `/advice-oracle` playground: http://localhost:8000/advice-oracle/playground

### Streamlit Frontend
```bash
streamlit run api/client.py
```
Access: http://localhost:8501

**Usage**:
- Plot twist: Enter story setup (e.g., "A chef finds a rare spice...").
- Zoltar: Share situation.

### Main Script
```bash
python main.py
```

## Project Structure

```
Langchain_Chatbot/
├── .env
├── .gitignore
├── .python-version
├── main.py
├── pyproject.toml
├── README.md
├── requirements.txt
├── uv.lock
├── api/
│   ├── app.py       # FastAPI + LangServe (2 chains)
│   └── client.py    # Streamlit frontend
└── chatbot/         # Legacy/standalone (not primary)
```

## API Endpoints

### `/plot-twist`
- POST `/plot-twist/invoke`
- Body: `{"input": {"topic": "story setup"}}`
- Response: `{"output": {"content": "plot twist"}}`

### `/advice-oracle`
- POST `/advice-oracle/invoke`
- Body: `{"input": {"topic": "situation"}}`
- Response: `{"output": {"content": "advice + lucky word"}}`

## Environment Variables

- `OPENROUTER_API_KEY`
- `GEMINI_API_KEY`
- `BACKEND_URL` (frontend, defaults to http://localhost:8000)

## How to Use

1. Start API server.
2. Run Streamlit client.
3. Interact:
   - Story setup → Plot twist.
   - Situation → Zoltar's advice.

## Deployment

Dockerfiles and docker-compose were created for containerization and local orchestration:

- `Dockerfile.api`: Builds the FastAPI backend image.
- `Dockerfile.client`: Builds the Streamlit frontend image.
- `Dockerfile.frontend`: Builds an additional frontend image.
- `docker-compose.yml`: Orchestrates backend and frontend services for local development (run `docker compose up`).

Images built from these Dockerfiles were pushed to DockerHub and deployed on Render.

### Live Deployments

- **Backend API** (`/plot-twist`, `/advice-oracle`): https://zoltar-api.onrender.com
  - API docs: https://zoltar-api.onrender.com/docs
- **Frontend** (LLM Lab: Zoltars' Advice & Plot Twists): https://zoltar-app.onrender.com

**Note**: Render free tier deployments may experience cold starts (initial delays on first request).

This README covers setup, local running, API usage, and deployed access for the LangChain LLM Lab application.
