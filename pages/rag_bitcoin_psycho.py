import streamlit as st
import pandas as pd
import numpy as np
import requests
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import plotly.express as px
from shared.theme import apply_theme
import webbrowser

st.set_page_config(
    page_title="RAG Bitcoin & Psychology",
    layout="wide"
)

apply_theme()

if st.button("⬅ Back to Home"):
    st.switch_page("app.py")


st.title("Bitcoin & Psychology RAG")
with st.container(horizontal_alignment='center'):
    st.image("assets/btc_psycho.jpg", width=250)



st.markdown("""
    This project focuses on building a **Retrival-Augmented Genereation (RAG)** that
    answers user queries based on specific source documents
    
    The system is developed using two document domains:
    - Satoshi Nakamoto BTC paper
    - Psychology: The science of human behavior a historical perspective  
    
    The documents undergo **text extraction, chunking, and embedding**, then are stored
    in a **FAISS vector database**. The system retrives the most relevant document chinks
    and combines them with locally running **Large Language Model via Ollama**.
""")

# Result and Tech Stack
st.divider()
st.header("Result and Tech Stack")

st.subheader("The Data")
tab1, tab2= st.tabs(["Bitcoin", "Psycho"])

with tab1:
    st.header("Bitcoin")
    st.image("assets/btc-paper.PNG", width=250)
    if st.button("BTC paper"):
        btc_url = "https://bitcoin.org/bitcoin.pdf"
        webbrowser.open_new_tab(btc_url)
    
with tab2:
    st.header("Psychology")
    st.image("assets/psycho-paper.PNG", width=250)
    if st.button("Psychology paper"):
        psycho_url = "https://diversitasjournal.com.br/diversitas_journal/article/download/2567/2154/16761"
        webbrowser.open_new_tab(psycho_url)

# Show the metrics
st.subheader("📊 Model Performance")
st.subheader("Bitcoin Answer")
with st.container(horizontal_alignment='center'):
    st.image("assets/rag_btc_psycho_assets/btc-answer.PNG")

st.subheader("Psychology Answer")
with st.container(horizontal_alignment='center'):
    st.image("assets/rag_btc_psycho_assets/psycho-answer.PNG")

st.divider()

# Tech Stack
st.subheader("🛠 Tech Stack")
st.caption(
    "Technologies used to build the RAG system, "
    "from data processing, modeling, and inference."
)

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg", width=60)
    st.caption("Python")

    

with col2:
    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/numpy/numpy-original.svg", width=60)
    st.caption("NumPy")

with col3:
    st.image("https://upload.wikimedia.org/wikipedia/commons/0/05/Scikit_learn_logo_small.svg", width=60)
    st.caption("Scikit-learn")

with col4:
    st.image("https://upload.wikimedia.org/wikipedia/commons/8/84/Matplotlib_icon.svg",width=60)
    st.caption("Matplotlib")

with col5:
    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg", width=60)
    st.caption("Pandas")

# Repository
st.divider()
st.subheader("Repository")
st.write("Sorry, not up yet :''))")

# col1, col2, col3 = st.columns(3)

# with col1:
#     st.link_button(
#         "GitHub Repository",
#         "https://github.com/yourusername/house-price-prediction"
#     )
# with col2:
#     st.link_button(
#         "Google Colab Notebook",
#         "https://colab.research.google.com/drive/your_notebook_id"
#     )

