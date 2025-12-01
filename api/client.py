import requests
import streamlit as st
import os

# --- CHANGE START ---
# Get the URL from environment variable, default to localhost for local testing
# In Docker, we will set this to "http://backend:8000"
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

def get_openrouter_response(input_text):
    response = requests.post(
        f"{BACKEND_URL}/plot-twist/invoke",  # Use the variable
        json = {'input' : {'topic': input_text}}
    )
    return response.json()['output']['content']

def get_oracle_response(input_text):
    response = requests.post(
        f"{BACKEND_URL}/advice-oracle/invoke", # Use the variable
        json = {'input' : {'topic': input_text}}
    )
    return response.json()['output']['content']

st.title("LLM Lab: Zoltars' Advice & Plot Twists")
input_text1 = st.text_input("Enter a story setup for a plot twist:", "A chef finds a rare spice...")
input_text2 = st.text_input("Seek wisdom from Zoltar (share your situation):")


if input_text1:
    plot_twist = get_openrouter_response(input_text1)
    st.subheader("Generated Plot Twist:")
    st.write(plot_twist)
if input_text2:
    advice = get_oracle_response(input_text2)
    st.subheader("Zoltar's Oracle:")
    st.write(advice)
