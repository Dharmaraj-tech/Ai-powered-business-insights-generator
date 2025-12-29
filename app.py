import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from insights import generate_insights
from predictor import predict_sales

st.set_page_config(page_title="AI Business Insights Generator", layout="wide")

st.title("📊 AI-Powered Business Insights Generator")

uploaded_file = st.file_uploader("Upload Business CSV File", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Business Data")
    st.dataframe(df)

    st.subheader("📈 Revenue Trend")
    fig, ax = plt.subplots()
    ax.plot(df['Date'], df['Revenue'])
    ax.set_xlabel("Date")
    ax.set_ylabel("Revenue")
    st.pyplot(fig)

    st.subheader("🧠 AI-Generated Insights")
    insights = generate_insights(df)
    for i in insights:
        st.success(i)

    st.subheader("🔮 Sales Prediction")
    future_sales = predict_sales(df)
    st.info(f"Predicted Next Day Sales: {future_sales}")

else:
    st.warning("Please upload a CSV file to generate insights.")
