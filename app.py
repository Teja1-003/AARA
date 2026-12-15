import streamlit as st
from aara_core.research_agent import run_research

st.set_page_config(page_title="AARA", layout="centered")

st.title("AARA – Agentic AI Research Assistant")

topic = st.text_input("Enter a research topic:")

if st.button("Run Research"):
    if topic.strip() == "":
        st.warning("Please enter a topic.")
    else:
        result = run_research(topic)
        st.text(result)
