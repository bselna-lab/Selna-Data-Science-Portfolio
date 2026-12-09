import pandas as pd
import numpy as np
import streamlit as st
from pathlib import Path
from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from scipy.cluster.hierarchy import linkage, dendrogram, fcluster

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

# Starting K-means clustering
st.header("3. K-means clustering")
st.write(    
    "K-means sorts the rows into k groups. It picks k center points, assigns "
    "each row to its nearest center, moves each center to the middle of its "
    "group, and repeats until nothing changes."
)

#slider for # of clusters

max_k = min(10, X_used.shape[0] - 1)
k = st.slider("Number of clusters (k)", min_value=2, max_value=max_k, value=min(3, max_k))

kmeans = KMeans(n_clusters=k, n_init=10, random_state=42)
labels = kmeans.fit_predict(X_used)
clusters = kmeans.fit_predict(X_used)


#adding scatterplot for K-means

# Reduce the data to 2 dimensions for visualization using PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_used)

# For comparison, visualize true labels using PCA (same 2D projection)
fig, ax = plt.subplots(figsize=(8, 6))

for cluster_label in np.unique(labels):
    mask = labels == cluster_label
    ax.scatter(
        X_pca[mask, 0], X_pca[mask, 1],
        alpha=0.7, edgecolor="k", s=60,
        label=f"Cluster {cluster_label}",
    )

ax.set_xlabel("Principal Component 1")
ax.set_ylabel("Principal Component 2")
ax.set_title(f"K-means clusters (k = {k}): 2D PCA projection")
ax.legend(loc="best")
ax.grid(True)
st.pyplot(fig)

st.caption(
    "Each dot is one row, colored by its cluster. The data has many features, "
    "so it is squashed down to two axes just for this picture. Clusters that "
    "form separate clumps are well separated. Clusters that overlap are not."
)

#diagnostic for how many clusters to choose
st.subheader("How many clusters should I actually use?")
@st.cache_data
def kmeans_diagnostics(data, max_k):
    ks = list(range(2, max_k + 1))
    inertias, silhouettes = [], []
    for k in ks:
        km = KMeans(n_clusters=k, n_init=10, random_state=42)
        km.fit(X_used)
        inertias.append(km.inertia_)  # inertia: sum of squared distances within clusters
        labels = km.labels_
        silhouettes.append(silhouette_score(X_used, labels))
    return ks, inertias, silhouettes
km, inertias, silhouettes = kmeans_diagnostics(X_used, max_k)

col1, col2 = st.columns(2)
with col1:
    fig_elbow, ax_elbow = plt.subplots()
    ax_elbow.plot(km, inertias, marker="o")
    ax_elbow.axvline(k, color="red", linestyle="--")
    ax_elbow.set_xlabel("Number of clusters (k)")
    ax_elbow.set_ylabel("Inertia")
    ax_elbow.set_title("Elbow plot")
    st.pyplot(fig_elbow)
    st.caption(
        "Inertia measures how spread out the rows are inside their clusters. "
        "It always drops as k grows, so look for the 'elbow' where the drop "
        "slows down. That k captures most of the structure without splitting "
        "the data too finely. The red line marks your current k."
    )
with col2:
    fig_sil, ax_sil = plt.subplots()
    ax_sil.plot(km, silhouettes, marker="o")
    ax_sil.axvline(k, color="red", linestyle="--")
    ax_sil.set_xlabel("Number of clusters (k)")
    ax_sil.set_ylabel("Average silhouette score")
    ax_sil.set_title("Silhouette scores")
    st.pyplot(fig_sil)
    st.caption(
        "The silhouette score (from -1 to 1) shows how well each row fits its "
        "own cluster compared with the nearest other cluster. Higher is "
        "better, so the tallest point is the best-supported k. Scores near 0 "
        "mean clusters overlap."
    )
best_k = km[silhouettes.index(max(silhouettes))]
st.write(
    f"The silhouette score is highest at k = {best_k}. "
    f"Your current choice, k = {k}, scores {silhouettes[k - 2]:.3f}."
)

st.header("4. Hierarchical Clustering")

st.write(
    "Hierarchical clustering starts with every row as its own cluster and "
    "repeatedly merges the two closest clusters until only one is left. "
    "The result is a tree, called a dendrogram, that shows the merge history."
)

linkage_method = st.selectbox(
    "Linkage method",
    ["ward", "complete", "average", "single"],
    help="How the distance between two clusters is measured. " \
    "Ward = Merges the pair that increases the overall spread the least. Usually makes compact, even-sized clusters." \
    "Complete = Uses the distance between the two farthest members. " \
    "Average = Uses the average distance across all pairs." \
    "Single = Uses the distance between the two closest members. Can make long, stringy chains.",
)

max_h = min(10, X_used.shape[0] - 1)
h_k = st.slider("Number of clusters to cut the tree into", 2, max_h, min(3, max_h))

Z = linkage(X_used, method=linkage_method)
h_labels = fcluster(Z, t=h_k, criterion="maxclust")

#making the dendrogram
st.subheader("The dendrogram:")

# Height of the cut line that gives exactly h_k clusters
cut_height = (Z[-(h_k - 1), 2] + Z[-h_k, 2]) / 2

fig_d, ax_d = plt.subplots(figsize=(10, 5))
dendrogram(
    Z,
    truncate_mode="lastp",
    p=30,
    color_threshold=cut_height,
    ax=ax_d,
)
ax_d.axhline(cut_height, color="red", linestyle="--")
ax_d.set_xlabel("Cluster (number of rows in parentheses)")
ax_d.set_ylabel("Distance when merged")
ax_d.set_title(f"Dendrogram ({linkage_method} linkage)")
st.pyplot(fig_d)

st.caption(
    "Read the tree from the bottom up. Each join shows two groups merging, and "
    "the height of the join is how different they were. The red dashed line is "
    "where the tree is cut. Each branch it crosses becomes one cluster, shown "
    "in its own color. Long vertical branches below the line mean the clusters "
    "are clearly distinct."
)

#5 Adding PCA
st.header("5. Principal Component Analysis (PCA)")
st.write("PCA finds new axes, called principal components, that combine your "
    "original features. The first component captures the most variation in "
    "the data, the second captures the most of what is left, and so on. "
    "Keeping just a few components can summarize many features."
)

#Adding the slider for components
max_pc = min(X_used.shape[0], X_used.shape[1])
if max_pc > 2:
    n_components = st.slider("Number of components to keep", 2, max_pc, min(3, max_pc),
    help="If the first few components capture most of the variation, you can describe your data with far fewer columns and lose little. The explained variance of a component is the share of the total variation it captures.",
    )
else:
    n_components = 2

pca_model = PCA(n_components=n_components)
X_pca_result = pca_model.fit_transform(X_used)
explained = pca_model.explained_variance_ratio_

#the explained variance plot
pcs = np.arange(1, n_components + 1)

fig_ev, ax_ev = plt.subplots()
ax_ev.bar(pcs, explained, label="Each component")
ax_ev.plot(pcs, np.cumsum(explained), marker="o", color="red", label="Running total")
ax_ev.set_xticks(pcs)
ax_ev.set_ylim(0, 1.05)
ax_ev.set_xlabel("Principal component")
ax_ev.set_ylabel("Share of total variation")
ax_ev.set_title("Explained variance")
ax_ev.legend(loc="center right")
st.pyplot(fig_ev)

st.write(
    f"Together, these {n_components} components capture "
    f"**{explained.sum():.1%}** of the variation in your data."
)
st.caption(
    "Each bar shows how much of the data's variation one component captures. "
    "The red line adds them up as you go. A good number of components is where "
    "the red line starts to flatten, because adding more gives little extra "
    "information. If a few bars are tall and the rest are tiny, the data can "
    "be summarized well with just a few components."
)

#the PCA Scatterplot
fig_pc, ax_pc = plt.subplots(figsize=(8, 6))
scatter = ax_pc.scatter(
    X_pca_result[:, 0], X_pca_result[:, 1],
    c=labels, cmap="viridis", alpha=0.7, edgecolor="k", s=60,
)
ax_pc.set_xlabel(f"Component 1 ({explained[0]:.1%} of variation)")
ax_pc.set_ylabel(f"Component 2 ({explained[1]:.1%} of variation)")
ax_pc.set_title("Data projected onto the first two components")
ax_pc.grid(True)
st.pyplot(fig_pc)

st.caption(
    "Each dot is one row, placed by its scores on the first two components. "
    "Dots are colored by their k-means cluster from section 3. If the colors "
    "form separate clumps, the clusters line up with the main directions of "
    "variation in the data. The axis labels show how much of the total "
    "variation each component captures."
)

