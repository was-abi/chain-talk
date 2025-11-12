import requests
import streamlit as st

def get_openrouter_response(input_text):
    response = requests.post(
        "http://localhost:8000/plot-twist/invoke",
        json = {'input' : {'topic': input_text}}
    )
    return response.json()['output']['content']

def get_oracle_response(input_text):
        response = requests.post(
            "http://localhost:8000/advice-oracle/invoke",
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
