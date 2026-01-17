import streamlit as st
import pandas as pd
from shared.theme import apply_theme

if st.button("⬅ Back to Home"):
    st.switch_page("app.py")

apply_theme()
st.title("Hi, Work is still in progress. Please come back later")