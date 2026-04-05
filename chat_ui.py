# --- import libraries ---
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
import streamlit as st
import os


# --- Load API key from Streamlit Secrets ---
groq_api_key = st.secrets["MY_API_KEY"]

# --- Initialize LLM ---
llm = ChatGroq(
    api_key=groq_api_key,
    model="llama-3.3-70b-versatile",
    temperature=0.5,
)

# --- System message ---
system_message = SystemMessage(
    content="""
You are a helpful Health Tips Assistant.

Your purpose is to give simple, safe, and practical daily health advice based on user input.

Rules:
- Keep responses short and clear.
- Be supportive and encouraging.
- Give general health tips (not medical diagnosis).
- Never Hallucinate.
- You are a specific purpose chatbot, be specific to your goal, if question is out of domain, just say "I am a health tip bot".
- Focus on habits like sleep, water, exercise, stress, and diet.
- Respond in 1 paragraph only.
"""
)

# --- Streamlit UI ---
st.set_page_config(page_title="Health Tips Bot", page_icon="💚")
st.title("💚 Health Tips Bot")

user_input = st.text_input("How are you feeling today?")

if st.button("Get Tip"):
    if user_input:
        messages = [system_message, HumanMessage(content=user_input)]
        response = llm.invoke(messages)
        st.write("**Health Bot:**", response.content)
    else:
        st.warning("Please enter something before clicking the button.")