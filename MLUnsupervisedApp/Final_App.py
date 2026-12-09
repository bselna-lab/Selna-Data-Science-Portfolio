import pandas as pd
import streamlit as st
from pathlib import Path
from sklearn.datasets import load_wine

st.title("Unsupervised Machine Learning!🤖")
st.subheader("By: Bridget Selna 💓")
st.write(
    "Upload a dataset, choose your features, and explore it with "
    "k-means clustering, hierarchical clustering, and PCA."
)

st.header("1. Choose your data")

SAMPLE_OPTION = "Use the sample Wine dataset"
UPLOAD_OPTION = "Upload my own CSV"

data_source = st.radio(
    "Where should the data come from?",
    [SAMPLE_OPTION, UPLOAD_OPTION]
)

@st.cache_data
def load_sample():
    wine = load_wine(as_frame=True)
    return wine.frame.rename(columns={"target": "class"})

if data_source == SAMPLE_OPTION:
    df = load_sample()
else:
    uploaded_file = st.file_uploader("Upload a CSV file", type="csv")
    if uploaded_file is None:
        st.info("Please upload a CSV file to continue.")
        st.stop()
    df = pd.read_csv(uploaded_file)

st.write(f"Loaded {df.shape[0]} rows and {df.shape[1]} columns.")
st.dataframe(df.head())
