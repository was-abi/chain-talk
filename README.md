# LangChain Chatbot Application: StoryCraft & Sage Spark

A versatile and engaging chatbot application built with LangChain, featuring multiple Large Language Model (LLM) integrations, including Google's Gemini and models accessible via OpenRouter. The application provides various interfaces for generating essays, crafting creative plot twists, and receiving personal advice from an oracle.

## Project Overview

This project demonstrates the power of LangChain in creating applications that can interact with different LLM providers through a unified interface. It consists of a FastAPI backend serving LangChain chains and a Streamlit frontend for user interaction, titled "StoryCraft & Sage Spark".

## Key Features & Functionality

- **API Server (`api/app.py`)**:
    - FastAPI-based backend serving LangChain chains.
    - Exposes three primary endpoints:
        - `/gemini-essay`: Utilizes Google's Gemini 2.5 Flash model to generate concise essays (approximately 100 words) on user-provided topics.
        - `/plot-twist`: Employs a Minimax model (minimax-m2:free) via OpenRouter to generate creative and surprising plot twists for story setups.
        - `/advice-oracle`: Introduces a "Zoltar's Oracle" feature that provides quirky, personalized advice and a 'Lucky Word' for the day, using a Minimax model via OpenRouter.
- **Streamlit Frontend (`api/client.py`)**:
    - Provides a user-friendly web interface under the title "StoryCraft & Sage Spark".
    - Allows users to input distinct topics for essay generation, story setups for plot twists, and situations for the oracle's advice.
    - Displays the generated content from the respective API endpoints with clear section headers.
- **Simple Entry Point (`main.py`)**:
    - A basic Python script that serves as a simple entry point, printing a "Hello from langchain-chatbot!" message.

## Technologies Learned/Used

Throughout the development of this project, the following technologies and concepts were utilized and learned:

- **Python**: The core programming language for the entire project.
- **LangChain**: A powerful framework for building applications with LLMs.
    - `ChatPromptTemplate`: For creating and structuring prompts to be sent to the LLMs.
    - `ChatOpenAI`, `ChatGoogleGenerativeAI`: Specific classes for integrating with OpenAI-based models (via OpenRouter) and Google's Gemini models, respectively.
    - `StrOutputParser`: A utility for parsing string outputs from language models.
    - Chains (using the `|` operator): A fundamental LangChain concept for chaining components (like prompts, models, and parsers) together in a sequence.
- **FastAPI**: A modern, fast (high-performance), web framework for building APIs with Python, used for creating the backend server.
- **LangServe**: A library from the LangChain ecosystem specifically designed for serving LangChain chains as API endpoints, simplifying the deployment of LLM-powered logic.
- **Streamlit**: An open-source Python library for building interactive web applications for machine learning and data science projects, used here for creating user interfaces.
- **Uvicorn**: A lightning-fast ASGI server implementation, used to run the FastAPI application.
- **OpenAI API**: Utilized for interacting with various language models through the OpenRouter service.
- **Google AI (Gemini API)**: Used to access Google's state-of-the-art Gemini 2.5 Flash model for essay generation.
- **OpenRouter**: A service that provides access to a wide range of language models from different providers, used here for the Minimax model.
- `python-dotenv`: A Python library for managing environment variables, allowing for secure storage of sensitive information like API keys.
- `sse_starlette`: (Server-Sent Events) An implementation for Starlette, likely used by LangServe for real-time updates from the server to the client.
- **uv (Python package manager)**: A fast Python package manager and installer, as indicated by the presence of `uv.lock` and `pyproject.toml` files, used for dependency management.

## Prerequisites

- Python 3.13 or higher.
- `uv` package manager (recommended for installation, as per `pyproject.toml`). Alternatively, `pip` can be used.
- The following API keys:
    - `OPENROUTER_API_KEY`: For accessing models via OpenRouter.
    - `GEMINI_API_KEY`: For accessing Google's Gemini models.
    - `LANGSMITH_API_KEY`: For LangChain tracing and debugging (optional but recommended).

## Setup and Installation Instructions

1.  **Clone the Repository**:
    ```bash
    git clone <your-repository-url>
    cd Langchain_Chatbot
    ```

2.  **Create Environment File**:
    Create a file named `.env` in the root directory of your project (`d:/Projects/Langchain_Chatbot/`) and add your API keys:
    ```env
    OPENROUTER_API_KEY=your_openrouter_api_key_here
    GEMINI_API_KEY=your_gemini_api_key_here
    LANGSMITH_API_KEY=your_langsmith_api_key_here
    ```

3.  **Install Dependencies**:
    Using `uv` (recommended):
    ```bash
    uv pip install -e .
    ```
    Or using `pip`:
    ```bash
    pip install -r requirements.txt
    ```

## Running the Project

The project consists of multiple components that can be run independently.

### 1. API Server

This component runs the FastAPI backend with LangServe.

-   **Command**:
    ```bash
    uv run uvicorn api.app:app --reload
    ```
    or
    ```bash
    python -m uvicorn api.app:app --reload
    ```
-   **Access**:
    -   API server: `http://localhost:8000`
    -   API documentation (Swagger UI): `http://localhost:8000/docs`
    -   LangServe playground for `/gemini-essay`: `http://localhost:8000/gemini-essay/playground`
    -   LangServe playground for `/plot-twist`: `http://localhost:8000/plot-twist/playground`
    -   LangServe playground for `/advice-oracle`: `http://localhost:8000/advice-oracle/playground`

### 2. Streamlit Frontend (Client for API)

This component provides the web interface that interacts with the API server, titled "StoryCraft & Sage Spark".

-   **Command**:
    ```bash
    streamlit run api/client.py
    ```
-   **Access**: `http://localhost:8501`
-   **Usage**:
    -   Enter a topic in the "Enter a topic for an essay:" field and press Enter to generate an essay using Gemini.
    -   Enter a story setup in the "Enter a story setup for a plot twist:" field (e.g., "A detective is about to arrest the butler...") and press Enter to generate a plot twist using OpenRouter/Minimax.
    -   Share your situation in the "Seek wisdom from Zoltar (share your situation):" field (e.g., "I'm feeling nervous about an important meeting...") and press Enter to receive advice from the oracle.

### 3. Simple Main Script

This is a basic script to test the Python environment.

-   **Command**:
    ```bash
    python main.py
    ```
-   **Expected Output**: `Hello from langchain-chatbot!`

## Project Structure

```
Langchain_Chatbot/
├── .env                 # Environment variables (API keys) - NOT committed to git
├── .gitignore           # Specifies files to be ignored by Git
├── .python-version      # Specifies Python version for the project
├── main.py              # Simple entry point script
├── pyproject.toml       # Project metadata and dependencies (for uv/pip)
├── README.md            # This file
├── requirements.txt     # List of Python dependencies (alternative to pyproject.toml)
├── task.md              # Step-by-step guide for modifying chatbot features
├── uv.lock              # Lock file for uv (ensures reproducible installs)
├── api/                 # Backend API server and frontend client directory
│   ├── app.py           # FastAPI application with LangServe routes
│   └── client.py        # Streamlit frontend for the API
└── chatbot/             # Standalone chatbot applications directory (less focus in current setup)
    ├── app.py           # (Potentially another chatbot variant)
    └── openrouter_app.py # Direct Streamlit chatbot using OpenRouter
```

## API Endpoints

### `/gemini-essay`

-   **Method**: POST
-   **Path**: `/gemini-essay/invoke`
-   **Request Body**:
    ```json
    {
      "input": {
        "topic": "your essay topic here"
      }
    }
    ```
-   **Response**: JSON object containing the generated essay content.
    ```json
    {
      "output": {
        "content": "Generated essay text..."
      }
    }
    ```

### `/plot-twist`

-   **Method**: POST
-   **Path**: `/plot-twist/invoke`
-   **Request Body**:
    ```json
    {
      "input": {
        "topic": "your story setup here"
      }
    }
    ```
-   **Response**: JSON object containing the generated plot twist.
    ```json
    {
      "output": {
        "content": "Generated plot twist text..."
      }
    }
    ```

### `/advice-oracle`

-   **Method**: POST
-   **Path**: `/advice-oracle/invoke`
-   **Request Body**:
    ```json
    {
      "input": {
        "topic": "your situation or query here"
      }
    }
    ```
-   **Response**: JSON object containing the oracle's advice and lucky word.
    ```json
    {
      "output": {
        "content": "Oracle's advice and lucky word..."
      }
    }
    ```

## Environment Variables

Ensure the following variables are set in your `.env` file:

-   `OPENROUTER_API_KEY`: Your API key from OpenRouter.
-   `GEMINI_API_KEY`: Your API key from Google AI Studio for Gemini.
-   `LANGSMITH_API_KEY`: Your API key from LangSmith for tracing (optional).

## How to Use the Applications

### Using the API and Streamlit Client (StoryCraft & Sage Spark)

1.  **Start the API Server**: Run the command for the API server (Section 2.1). Ensure it's running on `http://localhost:8000`.
2.  **Launch the Streamlit Client**: In a separate terminal, run the command for the Streamlit frontend (Section 2.2).
3.  **Interact with the UI**:
    *   **Essays**: Type a topic (e.g., "The importance of renewable energy") in the "Enter a topic for an essay:" box and press Enter. The generated essay will appear under "Generated Essay:".
    *   **Plot Twists**: Type a story setup (e.g., "A detective is about to arrest the butler for the murder of the wealthy lord.") in the "Enter a story setup for a plot twist:" box and press Enter. The generated plot twist will appear under "Generated Plot Twist:".
    *   **Oracle Advice**: Share a situation (e.g., "I'm starting a new job and I'm nervous.") in the "Seek wisdom from Zoltar (share your situation):" box and press Enter. The oracle's advice will appear under "Zoltar's Oracle:".

This README provides a comprehensive guide to understanding, setting up, and running your updated LangChain Chatbot application, "StoryCraft & Sage Spark".
