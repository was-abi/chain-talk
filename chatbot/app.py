from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

# Set environment variables from .env file
gemini_api_key = os.getenv("GEMINI_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGSMITH_API_KEY")

# Create prompt template with system and user messages
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Please respond to the user queries."),
    ("user", "Question:{question}")
])

# Initialize the Gemini Google Generative AI LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=gemini_api_key,
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2
    # add additional params as needed
)

# Initialize output parser
output_parser = StrOutputParser()

# Compose the chain properly using pipe (|) operator and parentheses
chain = prompt | llm | output_parser

# Streamlit UI
st.title('Langchain Demo With GEMINI API')
input_text = st.text_input("Search the topic you want")

if input_text:
    # Pass the question input to the chain and display the output
    result = chain.invoke({'question': input_text})
    st.write(result)
