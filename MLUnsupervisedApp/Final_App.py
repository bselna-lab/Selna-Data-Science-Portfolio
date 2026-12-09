import pandas as pd
import streamlit as st
from pathlib import Path
from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler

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

st.header("2. Choose your features:")

numeric_cols = df.select_dtypes(include="number").columns.tolist()
# Preselect every numeric column except the wine "class" label
default_features = [c for c in numeric_cols if c != "class"]

features = st.multiselect(
    "Which columns should be used as features?",
    options=numeric_cols,
    default=default_features,
)

# Need at least two features: adding message
if len(features) < 2:
    st.warning("Please pick at least two features to continue.")
    st.stop()

#Dropping rows with missing values in the chosen columns
X = df[features].dropna()
st.write(f"Using {X.shape[0]} rows and {len(features)} features.")

scale = st.checkbox("Standardize features (recommended)", value=True)
st.caption(
    "Standardizing puts every feature on the same scale (mean 0, spread 1). "
    "Without it, features with big numbers, like proline in the wine data, "
    "can dominate the results."
    "(HIGHLY RECOMMENDED)"
)

if scale:
    X_used = StandardScaler().fit_transform(X)
else:
    X_used = X.values