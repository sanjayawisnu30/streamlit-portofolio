import streamlit as st
import pandas as pd
import numpy as np
import requests
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import plotly.express as px
from shared.theme import apply_theme

st.set_page_config(
    page_title="Steam Game Recommendation",
    layout="wide"
)

apply_theme()

if st.button("⬅ Back to Home"):
    st.switch_page("app.py")


st.title("Steam Games Recommendation")
st.header("Rekomendasi Game Steam")
with st.container(horizontal_alignment='center'):
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/8/83/Steam_icon_logo.svg/1200px-Steam_icon_logo.svg.png", width=400)

st.markdown("""
This project implements a Steam game recommendation system using a 
**Hybrid Recommendation System** that combines **Content-Based Filtering** and **Collaborative Filtering**
to deliver more accurate, personalized, but flexible recommendations.

**Content-Based Filtering** approach is using game metadata such as **genres, tags, descprition, etc**
to compute similarity between games using vectorization techniques and similarity metrics.
**Collaborative Filtering** utilizes user-item interaction patterns, such as
playtime data to infer user preferences based on similarities with other users.
**Hybrid Recommender System** are combined the two method.
""")

# Result and Tech Stack
st.subheader("📊 Model Performance")
st.subheader("Recommender Result")
with st.container(horizontal_alignment='center'):
    st.image("assets/recom_inference.PNG")

# Tech Stack
st.subheader("🛠 Tech Stack")
st.caption(
    "Technologies used to build the steam games recommendation, "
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
st.link_button(
        "Colab Notebook Repository",
        "https://colab.research.google.com/drive/1Wr5OHI90vTJJmhj0tlHsYb7ZM_aYgeZd?usp=sharing"
    )