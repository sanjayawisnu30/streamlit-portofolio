import streamlit as st
import pandas as pd
from shared.theme import apply_theme

# Page Config
st.set_page_config(
    page_title="Sanjaya Wisnu | AI Portfolio",
    layout="wide"
)

# Theme for color background and a couple of button styling
# Of course its "Generated"
apply_theme()

# Profile
col_photo, col_intro = st.columns([1, 3])

with col_photo:
    link_linkedin = "linkedin.com/in/sanjaya-wisnu-ramadhan30/"
    link_github = "github.com/sanjayawisnu30"
    st.image("assets/profile.jpg", width=220)
    st.markdown("### Sanjaya Wisnu Ramadhan")
    st.write("📧 sanjayawisnu16@gmail.com")
    st.write("💼 [linkedin.com/in/sanjaya-wisnu-ramadhan30/](%s)"% link_linkedin)
    st.write("💻 [github.com/sanjayawisnu30](%s)"% link_github)

with col_intro:
    st.title("Hi, I'm Wisnu 👋")
    st.subheader("Artificial Intelligence & Machine Learning Enthusiast")
    st.write(
        """
        Welcome to my simple portofolio, I'm an ordinary citizen who focused
        on **Data, Machine Learning, and Artificial Intelligence**. 
        
        I have a lot of interests
        and willing to learn and try something new :D
        """
    )
    st.divider()
    
    # Statistic
    col1, col2, col3 = st.columns(3)
    col1.metric("Projects", "**10+**")
    col1.caption("It's a new page, of course not all of My project written already")
    col2.metric("ML Models", "**10+**")
    col2.caption("It's also basically My project, but more specific")
    col3.metric("Focus", "**AI, ML, & Data**")
    col3.caption("And of course My Other Interest")

# Project
st.divider()
st.header("📂 Projects")

col1, col2, col3 = st.columns(3)

with col1:
    with st.expander("House Price Prediction"):
        st.image("assets/house_price.jpg", width=500)
        st.write(
            """
            **Description**  
            Predict house prices using structured housing data.

            **Approach**
            - Data cleaning & feature selection
            - XGBoost
            - Model evaluation

            **Metrics**
            - MAE
            - RMSE
            - R²

            **Tech Stack**
            - Python
            - Pandas
            - Scikit-learn
            """
        )

        if st.button("Open Project", key="house_price"):
            st.switch_page("pages/house_price_prediction.py")

with col2:
    with st.expander("Bitcoin and Psychology RAG"):
        with st.container(horizontal_alignment='center'):
            st.image("assets/btc_psycho.jpg", width=200)
        st.write(
            """
            **Description**  
            Document-based RAG System (Bitcoin & Psychology) using local LLM.

            **Approach**
            - Vector Store
            - LLM
            - RAG

            **Tech Stack**
            - Python
            - Ollama
            - Langchain
            - Groq API
            - FAISS (Vector Database)
            """
        )

        if st.button("Open Project", key="btc_rag"):
            st.switch_page("pages/rag_bitcoin_psycho.py")

with col3:
    with st.expander("Steam game Recommender system (Local Only)"):
        with st.container(horizontal_alignment='center'):
            st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/8/83/Steam_icon_logo.svg/1200px-Steam_icon_logo.svg.png", width=250)
        st.write(
            """
            **Description**  
            Steam game recommendation system (Content-Based + Collaborative Filtering).

            **Approach**
            - Recommender Systems
            - Clustering Modelling
            - Unsupervised Learning

            **Tech Stack**
            - Python
            - Scikit-learn
            - Pandas
            """
        )

        if st.button("Open Project", key="steam"):
            st.switch_page("pages/steam_recom.py")

if st.button("View All Projects", key="whole_project"):
    st.switch_page("pages/project.py")

st.divider()

# Tech Stack
st.header("🛠 Tech Stack")

cols = st.columns(3)

with cols[0]:
    st.markdown("""
    ### 🤖 Artificial Intelligence & Machine Learning
    - Artificial Intelligence (AI)  
    - Machine Learning (Supervised & Unsupervised Learning)  
    - Deep Learning  
    - Natural Language Processing (NLP)  
    - Large Language Models (LLM – Hugging Face, Ollama)""")

    st.markdown("""
    ### 🎨 Design
    - User Interface (UI)  
    - User Experience (UX)  
    - Content Design
    """)

with cols[1]:
    st.markdown("""
    ### 📊 Data Science & Analysis
    - Data Science & Data Mining
    - Data Analysis & Statistical Analysis  
    - Data Visualization (Tableau, Excel, Matplotlib)
    """)

    st.markdown("""
    ### 🧰 Software & Tools
    - Python, SQL  
    - Google Colab, Jupyter Notebook  
    - Tableau  
    - GitHub  
    - Figma  
    - Microsoft Office (PowerPoint, Word, Excel)  
    - Machine Learning & Data Mining Libraries (Scikit-learn, TensorFlow, PyTorch)
    """)

with cols[2]:
    st.markdown("""
    ### 💻 Programming & Databases
    - Python (NumPy, Pandas, Scikit-learn, TensorFlow, PyTorch)  
    - SQL  
    - Database Management (MySQL)
    """)
    
    st.markdown("""
    ### 🌍 Languages
    - **Bahasa Indonesia** — Native  
    - **English**  
    - PTESOL UPI Score: **513**  
    - EF SET English Certificate: **C1 Advanced**
    """)

# Tech Logo
st.divider()
st.subheader("⚙️ Technologies")

cols = st.columns(8)

with cols[0]:
    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg", width=50)
with cols[1]:
    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg", width=50)
with cols[2]:
    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/numpy/numpy-original.svg", width=50)
with cols[3]:
    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/scikitlearn/scikitlearn-original.svg", width=50)
with cols[4]:
    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/tensorflow/tensorflow-original.svg", width=50)
with cols[5]:
    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pytorch/pytorch-original.svg", width=50)
with cols[6]:
    st.image("https://img.icons8.com/external-tal-revivo-color-tal-revivo/1200/external-mysql-an-open-source-relational-database-management-system-logo-color-tal-revivo.jpg", width=50)
with cols[7]:
    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/github/github-original.svg", width=50)

st.divider()
st.subheader("Other Interest?")
st.write(".......... Work on Progress")


