import numpy as np
import pandas as pd
import streamlit as st
from pathlib import Path
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.tree import DecisionTreeRegressor, DecisionTreeClassifier, plot_tree


st.title("Unsupervised Machine Learning!🤖")
st.subheader("By: Bridget Selna 💓")
st.write(
    "Upload a dataset, choose your features, and explore it with "
    "k-means clustering, hierarchical clustering, and PCA."
)
st.header("1. Choose your data")
data_source = st.radio(
    "Where should the data come from?",
    ["Use the sample Wine dataset", "Upload my own CSV"]
)
@st.cache_data
def load_sample():
    # wine.csv lives in the same folder as this .py file
    return pd.read_csv(Path(__file__).parent / "wine.csv")

if data_source == "Use the sample Wine dataset":
    df = load_sample
else:
    uploaded_file = st.file_uploader("Upload a CSV file", type="csv")
    if uploaded_file is None:
        st.info("Please upload a CSV file to continue.")
        st.stop()
    df = pd.read_csv(uploaded_file)

st.write(f"Loaded {df.shape[0]} rows and {df.shape[1]} columns.")
st.dataframe(df.head())
