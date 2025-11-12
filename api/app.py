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

#prompt1 = ChatPromptTemplate.from_template("Write me an essay about {topic} in 100 words.")
prompt2 = ChatPromptTemplate.from_template(
        "You are a master of plot twists. Given a simple story setup: {topic}, generate a surprising and unexpected plot twist. Explain the twist in a few sentences. Make it clever and change the direction of the story significantly."
    )
prompt_oracle = ChatPromptTemplate.from_template(
        "You are a quirky, all-knowing oracle named Zoltar. "
        "Users will share a situation or ask for advice. "
        "Provide a unique, slightly mysterious, but surprisingly helpful piece of advice. "
        "Also, suggest a single 'Lucky Word' for the day related to their query. "
        "Keep your response concise and engaging (under 150 words).\n\n"
        "User's Situation/Query: {topic}"
    )

chain_oracle = prompt_oracle | llm_gemini
plot_twist_chain = prompt2 | llm_openrouter

add_routes(
        app,
        plot_twist_chain,
        path="/plot-twist"
    )
add_routes(
        app,
        chain_oracle,
        path="/advice-oracle"
    )

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)