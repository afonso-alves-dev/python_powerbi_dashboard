import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Business Intelligence Dashboard")

file = st.file_uploader("Upload CSV", type=["csv"])

if file:
    df = pd.read_csv(file)

    st.sidebar.header("Filters")
    cols = df.columns
    column = st.sidebar.selectbox("Column", cols)

    st.subheader("Dataset")
    st.dataframe(df.head())

    if df[column].dtype != "object":
        fig = px.histogram(df, x=column)
        st.plotly_chart(fig)

    if len(df.select_dtypes("number").columns) > 1:
        x = st.selectbox("X axis", df.select_dtypes("number").columns)
        y = st.selectbox("Y axis", df.select_dtypes("number").columns)
        fig2 = px.scatter(df, x=x, y=y)
        st.plotly_chart(fig2)