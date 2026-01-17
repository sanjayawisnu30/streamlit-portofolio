import streamlit as st

def apply_theme():
    st.markdown(
        """
        <style>
        /* Background utama */
        .stApp {
            background-color: #00352F;
            color: white;
        }

        /* Sidebar (jika muncul) */
        section[data-testid="stSidebar"] {
            background-color: #002822;
        }

        /* Text */
        h1, h2, h3, h4 {
            color: #E6FFFA;
        }

        p, label, span, div {
            color: #F0FFFA;
        }

        /* Button */
        .stButton>button {
            background-color: #00BFA6;
            color: black;
            border-radius: 8px;
            border: none;
            padding: 8px 16px;
        }

        /* Dataframe */
        .stDataFrame {
            background-color: #004A40;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
