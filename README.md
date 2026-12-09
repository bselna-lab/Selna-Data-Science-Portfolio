# Selna-Data-Science-Portfolio
## A collection of coding and data projects from Introduction to Data Science, covering data cleaning, interactive apps, and machine learning.

## At a Glance

| Project | Summary | Links |
|---|---|---|
| **1. Basic Streamlit App** | Interactive app to compare two NBA players' yearly statistics using team/player filters, tables, and charts. | [Folder](basic_streamlit_app/) · [Live App](https://selna-data-science-portfolio-mcpd7cqkk77sjusthod8rz.streamlit.app/) |
| **2. Tidy Data Project: Mutant Moneyball** | Cleaned and reshaped messy X-Men comic valuation data into tidy format to analyze price trends across decades. | [Folder](TidyData-Project/) |
| **3. Machine Learning Streamlit App** | No-code supervised learning app for training, tuning, and evaluating decision tree regressors and classifiers. | [Folder](MLStreamlitApp/) · [Live App](https://bselna-lab-selna-data-science-portfo-mlstreamlitappmyapp-csgkef.streamlit.app/) |
| **4. Unsupervised Machine Learning Streamlit App** | Interactive exploration tool for discovering hidden patterns in unlabeled data using k-means, hierarchical clustering, and PCA. | [Folder](MLUnsupervisedApp/) · [Live App](https://selna-data-science-portfolio-uq2sct7rjtujtgf6gtb6ng.streamlit.app/#how-many-clusters-should-i-actually-use) |

## Projects:

### 1. [Basic Streamlit App](basic_streamlit_app/)
For this project, I used a dataset of NBA player statistics to build a basic Streamlit app. This app lets you explore and compare 2 NBA players' statistics. You can then pick a team, then a player from that team, and use the slider feature to zero in on one specific year to compare. Finally, you can view the results in the table and charts that are displayed. 

**Deployed app:** [open the deployed app](https://selna-data-science-portfolio-mcpd7cqkk77sjusthod8rz.streamlit.app/)

**Project folder:** [BasicStreamlitApp](basic_streamlit_app/)

### 2. [Tidy Data Project: Mutant Moneyball](TidyData-Project/)
Through this project, I cleaned and explored a messy dataset of X-Men comic collection values. I reshaped the data from wide to long format with 'melt()', split combined column names with 'str.split()', cleaned dollar-formatted text into numbers, and handled missing values. I then summarized the tidy data with pivot tables, bar charts, and box plots. The main finding is that collection values fall steeply from the 1960s to the 1990s in every valuation source.

**Project folder:** [TidyDataProject](TidyData-Project/)

### 3. [Machine Learning Streamlit App](MLStreamlitApp/)

Through this project, I built an interactive app where anyone can train a machine learning model without writing code. You can use the sample Spotify dataset or upload your own CSV, pick which column to predict, and the app trains a decision tree (a regressor for number targets and a classifier for category targets). Sliders adjust the model's hyperparameters (`max_depth` and `min_samples_split`), and the model retrains each time. A grid search button suggests settings, and the app shows test metrics, including R² and MAE, or accuracy, precision, and recall, a chart, and a picture of the tree, all explained in plain language.

**Deployed app:** [open the deployed app](https://bselna-lab-selna-data-science-portfo-mlstreamlitappmyapp-csgkef.streamlit.app/)

**Project folder:** [UnsupervisedMLStreamlitApp](MLStreamlitApp/)

### 3. [Unsupervised Machine Learning Streamlit App](UnsupervisedMLApp/)

Through this project, I built an interactive app for exploring unlabeled datasets without writing code. Users can analyze the built-in Wine dataset or upload their own CSV, select which numeric features to include, and toggle feature standardization on or off before running three unsupervised learning methods: k-means clustering, hierarchical clustering, and principal component analysis (PCA). Sliders and dropdowns adjust key settings in real time—including the number of clusters (`k`), linkage method (`ward`, `complete`, `average`, or `single`), tree cut height, and number of principal components—while updating cluster scatterplots, an elbow plot, silhouette scores, a dendrogram, and an explained-variance chart, all accompanied by plain-language explanations.


**Deployed app:** [open the deployed app](https://selna-data-science-portfolio-uq2sct7rjtujtgf6gtb6ng.streamlit.app/#how-many-clusters-should-i-actually-use)

**Project folder:** [MLStreamlitApp](UnsupervisedMLApp/)

## How These Projects Fit Together
My first project, the Streamlit app, shows that I can build an interactive tool that people can use and explore. The Tidy Data project covers the step that comes before any app or analysis: getting messy data into a tidy shape that is more easily used and trusted. The Machine Learning app adds two more skills to my portfolio: interactive Python, since users can upload data and change settings, and see results update instantly, and model deployment, since the trained model runs in a public app on Streamlit Community Cloud that anyone can open with a link. The ML app lets users predict a target column and evaluate model accuracy. My final project, the Unsupervised Machine Learning app, builds on that foundation by moving from predicting known labels to discovering hidden structure in data-combining preprocessing (`StandardScaler`), clustering (`KMeans` and hierarchical linkage), and dimensionality reduction (`PCA`) with diagnostic visuals that help users choose and interpret parameters on their own.


## Skills

| Area | Tools |
|---|---|
| Programming | Python |
| Data cleaning and analysis | pandas, NumPy, tidy data principles |
| Machine learning | scikit-learn (decision trees, grid search, k-means, PCA, StandardScaler), SciPy (hierarchical clustering) |
| Visualization | matplotlib, seaborn |
| App development | Streamlit |
| Version control | Git, GitHub |
