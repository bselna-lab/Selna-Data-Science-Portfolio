# Unsupervised Machine Learning Explorer🤖
An interactive Streamlit app for exploring a dataset with three unsupervised machine learning methods: k-means clustering, hierarchical clustering, and principal component analysis (PCA).

## Overview
Unsupervised learning looks for structure in data without a "right answer" to predict. This app lets you load a dataset, choose which columns to analyze, and see how three different methods find groups and patterns in it. Every method has a setting you can change, and the results update right away. Each chart comes with a short plain-language explanation of how to read it.

With the app you can:
- use the built-in sample dataset (Wine) or upload your own CSV file.
- Choose which numeric columns should be used as features (picking at least 2)
- Turn feature standardization on or off and see how it changes the results (standardization is highly recommended)
- - Run **k-means clustering** and use an elbow plot and silhouette scores to choose the number of clusters
- Run **hierarchical clustering** and explore the dendrogram with different linkage methods
- Run **PCA** and see how much of the data's variation each component captures

This project builds on the supervised models from my earlier portfolio projects. Here, there is no target to predict, so the goal is to understand the structure of the data itself.

## Live App
**[Open the deployed app](https://selna-data-science-portfolio-uq2sct7rjtujtgf6gtb6ng.streamlit.app/#how-many-clusters-should-i-actually-use)**


## Data

The built-in sample is the **Wine dataset**: 178 wines from three cultivars, each described by 13 chemical measurements (such as alcohol, flavanoids, and proline). The app loads it through scikit-learn's `load_wine`, which is a copy of the UCI Wine data. The `class` column (the true wine type) is left out of the default features so the clustering does not use the answer.

- OpenML: <https://www.openml.org/d/187>
- UCI Machine Learning Repository: <https://archive.ics.uci.edu/dataset/109/wine>
- Citation: Aeberhard, S. & Forina, M. (1992). Wine [Dataset]. UCI Machine Learning Repository. <https://doi.org/10.24432/C5PC7J> (CC BY 4.0)

You can also upload any CSV file. Only numeric columns can be used as features, and rows with missing values in the chosen columns are dropped.

## Instructions for running the app locally📌
1. Clone the repo: `git clone https://github.com/bselna-lab/Selna-Data-Science-Portfolio.git`
2. Go to the folder: `cd Selna-Data-Science-Portfolio/MLUnsupervisedApp`
3. Install libraries: `pip install -r requirements.txt`
4. Run: `streamlit run Final_App.py`

## Libraries

These are the versions the deployed app runs on (listed in `requirements.txt`):

| Library | Version | Used for |
|---|---|---|
| streamlit | 1.68.0 | The app and its widgets |
| pandas | 3.1.2 | Loading and handling data |
| numpy | 2.5.5 | Array math |
| matplotlib | 3.11.2 | Charts |
| scikit-learn | 1.9.1 | K-means, PCA, standardization, silhouette score |
| scipy | 1.18.1 | Hierarchical clustering and dendrograms |

## Models and Hyperparameters

All three methods run on the features you select. By default, the features are standardized first (mean 0, spread 1) so that columns with large numbers do not dominate. You can turn this off with a checkbox.

| Method | Hyperparameter(s) you can adjust | What you see |
|---|---|---|
| **K-means** (scikit-learn `KMeans`) | Number of clusters (k), slider from 2 to 10 | Cluster scatterplot, elbow plot, and silhouette score plot to help choose k |
| **Hierarchical clustering** (SciPy `linkage`) | Linkage method (ward, complete, average, single) and the number of clusters to cut the tree into | Dendrogram with a cut line and colored clusters |
| **PCA** (scikit-learn `PCA`) | Number of components to keep | Explained variance chart and a scatterplot of the first two components |

## A Few Results
**K-means Cluster Scatter Plot**
<img width="1484" height="1132" alt="image" src="https://github.com/user-attachments/assets/5afbcb9c-2139-44ce-9a7c-a3c117ab2ab3" />
**Hierarchical Clustering Dendrogram**
<img width="1642" height="1122" alt="image" src="https://github.com/user-attachments/assets/1d956714-4afc-4d0b-b169-b54388c2ebc4" />
**PCA Explained Variance Chart**
<img width="1724" height="1140" alt="image" src="https://github.com/user-attachments/assets/ac84c547-54c9-4d37-aa61-294c9f77e3ec" />
**PCA Scatter Plot**
<img width="1634" height="1162" alt="image" src="https://github.com/user-attachments/assets/a68ad310-3203-4e81-b685-b968ca1d8549" />

## References
- Streamlit cheet sheet: <[https://docs.streamlit.io](https://cheat-sheet.streamlit.app/)>
- scikit-learn user guide, clustering: <https://scikit-learn.org/stable/modules/clustering.html>
- scikit-learn user guide, PCA: <https://scikit-learn.org/stable/modules/decomposition.html#pca>
- SciPy `dendrogram` documentation: <https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.dendrogram.html>



