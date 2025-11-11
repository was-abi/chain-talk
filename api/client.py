import requests
import streamlit as st

def get_openrouter_response(input_text):
    response = requests.post(
        "http://localhost:8000/openrouter-poem/invoke",
        json = {'input' : {'topic': input_text}}
    )
    return response.json()['output']['content']

def get_gemini_response(input_text):
    response = requests.post(
        "http://localhost:8000/gemini-essay/invoke",
        json = {'input' : {'topic': input_text}}
    )
    return response.json()['output']['content']

st.title("LangChain demo with essay writer and poem writer")
input_text1 = st.text_input("Enter a topic for an essay:")
input_text2 = st.text_input("Enter a topic for a poem:")

if input_text1:
    essay = get_gemini_response(input_text1)
    st.subheader("Generated Essay:")
    st.write(essay)
if input_text2:
    poem = get_openrouter_response(input_text2)
    st.subheader("Generated Poem:")
    st.write(poem)