from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langserve import add_routes
import uvicorn
import os

from dotenv import load_dotenv
load_dotenv()

openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
gemini_api_key = os.getenv("GEMINI_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGSMITH_API_KEY")



app = FastAPI(
    title="LangServe with Multiple LLMs", 
    version="1.0", 
    description="An example FastAPI app using LangServe with multiple LLMs"
    )

llm_gemini = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=gemini_api_key)
llm_openrouter = ChatOpenAI(
    api_key=openrouter_api_key,
    base_url="https://openrouter.ai/api/v1",
    model="minimax/minimax-m2:free",
)

prompt1 = ChatPromptTemplate.from_template("Write me an essay about {topic} in 100 words.")
prompt2 = ChatPromptTemplate.from_template("Write me a poem about {topic} wiht 100 words")

add_routes(
    app,
    prompt1 | llm_gemini,
    path="/gemini-essay"
)
add_routes(
    app,
    prompt2 | llm_openrouter,
    path="/openrouter-poem"
)

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)