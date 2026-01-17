import streamlit as st
import pandas as pd
import numpy as np
import requests
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import plotly.express as px
from shared.theme import apply_theme

st.set_page_config(
    page_title="House Price Prediction",
    layout="wide"
)

apply_theme()

if st.button("⬅ Back to Home"):
    st.switch_page("app.py")


st.title("House Price Prediction")
st.header("Prediksi Harga Rumah")
with st.container(horizontal_alignment='center'):
    st.image("assets/house_price.jpg", width=750)



st.markdown("""
So this project focuses on building **House Price Prediction System**
using the input of house specification using **XGBOOST** as model who return
the best result. The development process includes data preprocessing, feature selection, model training
and performance evaluation using standard regression metrics
            
For implementation, the trained model is deployed as a REST API using FastAPI and containerized with Docker.
""")

# Result and Tech Stack
st.divider()
st.header("Result and Tech Stack")

DATA_PATH = "data/house_price_result.csv"
df = pd.read_csv(DATA_PATH)
required_cols = {"Actual", "Predicted"}
if not required_cols.issubset(df.columns):
    st.error("Tidak ada kolom yang sesuai di CSV")
    st.stop()

y_true = df["Actual"]
y_pred = df["Predicted"]

mae = mean_absolute_error(y_true, y_pred)
rmse = np.sqrt(mean_squared_error(y_true, y_pred))
r2 = r2_score(y_true, y_pred)

# Show the metrics
st.subheader("📊 Model Performance")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("MAE", "2506")
    st.caption("Mean Absolute Error")

with col2:
    st.metric("RMSE", "3293")
    st.caption("Root Mean Squared Error")

with col3:
    st.metric("R² Score", "0.9985")
    st.caption("Model explanatory power")

st.markdown("""
MAE and RMSE is relative to the predicted value. 
simply, its like the predicted value +- the MAE or RMSE value
""")

st.divider()

st.subheader("Data actual and predicted (first 5)")
st.dataframe(
    df[["Actual", "Predicted"]].head(),
    use_container_width=True
)


fig = px.scatter(
    df,
    x="Actual",
    y="Predicted",
    labels={
        "SalePrice": "Actual Price",
        "PredictedPrice": "Predicted Price"
    },
    title="Actual vs Predicted House Prices"
)

fig.add_shape(
    type="line",
    x0=y_true.min(),
    y0=y_true.min(),
    x1=y_true.max(),
    y1=y_true.max(),
    line=dict(dash="dash")
)

# Charting
st.plotly_chart(fig, use_container_width=True)

# Tech Stack
st.subheader("🛠 Tech Stack")
st.caption(
    "Technologies used to build the house price prediction system, "
    "from data processing and modeling to deployment."
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg", width=60)
    st.caption("Python")

    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg", width=60)
    st.caption("Pandas")

    st.image("https://upload.wikimedia.org/wikipedia/commons/8/84/Matplotlib_icon.svg",width=60)
    st.caption("Matplotlib")


with col2:
    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/numpy/numpy-original.svg", width=60)
    st.caption("NumPy")

    st.image("https://upload.wikimedia.org/wikipedia/commons/6/69/XGBoost_logo.png", width=60)
    st.caption("XGBoost")

with col3:
    st.image("https://upload.wikimedia.org/wikipedia/commons/0/05/Scikit_learn_logo_small.svg", width=60)
    st.caption("Scikit-learn")

    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/fastapi/fastapi-original.svg", width=60)
    st.caption("FastAPI")

with col4:
    st.image("https://cdn.jsdelivr.net/gh/devicons/devicon/icons/docker/docker-original.svg", width=60)
    st.caption("Docker")

    st.image("https://mlflow.org/docs/latest/api_reference/_static/MLflow-logo-final-black.png", width=60)
    st.caption("MLflow")

# Repository
st.divider()
col1, col2, col3 = st.columns(3)

with col1:
    st.link_button(
        "GitHub Repository",
        "https://github.com/sanjayawisnu30/house_price_prediciton_xgb"
    )


# inference
st.divider()
st.header("Wanna Try?")

st.markdown("""
Upload your CSV dile with house data, and press the **Predict** button.
Model will process your data and show the prediction results.
""")
# Upload CSV
uploaded_file = st.file_uploader(
    "Upload your CSV file here ",
    type=["csv"]
)

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    # Preprocess based on real data
    df = df.drop(columns=["1stFlrSF", "2ndFlrSF", "3SsnPorch"], errors="ignore")

    num_cols = df.select_dtypes(include=["number"]).columns
    cat_cols = df.select_dtypes(exclude=["number"]).columns

    df[num_cols] = df[num_cols].replace([np.inf, -np.inf], np.nan)
    df[num_cols] = df[num_cols].fillna(0)

    df[cat_cols] = df[cat_cols].fillna("")

    st.subheader("Data Input")
    st.dataframe(df.head(), use_container_width=True)

    if st.button("Predict"):
        api_url = "http://localhost:8000/predict"
        predictions = []

        total_rows = len(df)

        progress_bar = st.progress(0)
        status_text = st.empty()

        with st.spinner("Try to Predict..."):
            for i in range(total_rows):
                json_data = df.iloc[i].to_dict()

                try:
                    response = requests.post(
                        api_url,
                        json=json_data
                    )

                    if response.status_code == 200:
                        result = response.json()
                        predictions.append(result["SalePrice"])
                    else:
                        st.error(f"API Error (row {i}) or I turn off the server :))))")
                        st.code(response.text)
                        predictions.append(None)

                except Exception as e:
                    st.error(f"Error row {i}: {e}")
                    predictions.append(None)

                # =====================
                # UPDATE PROGRESS
                # =====================
                progress = (i + 1) / total_rows
                progress_bar.progress(progress)
                status_text.text(f"🔄 Processing {i + 1} / {total_rows}")

        progress_bar.progress(1.0)
        status_text.text("Prediction Done")

        # =====================
        # OUTPUT
        # =====================
        df_result = df.copy()
        df_result["PredictedPrice"] = predictions

        st.success("All data is predicted")
        st.subheader("Prediction Result")
        st.dataframe(df_result, use_container_width=True)

st.divider()

