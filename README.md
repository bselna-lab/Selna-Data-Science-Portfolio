# Selna-Data-Science-Portfolio
## A collection of coding and data projects from Introduction to Data Science, covering data cleaning, interactive apps, and machine learning.

## Projects:

### 1. [Basic Streamlit App](basic_streamlit_app/)
Through this project, I used a dataset about NBA player statistics to make a basic Streamlit app. This app lets you explore and you can compare 2 NBA players' statistics. You can then pick a team, then a player from that team, and use the slider feature to zero in on one specific year to compare. Finally, you can view the results in the table and charts that are displayed. 
**Deployed app:** [open the deployed app]([https://bselna-lab-selna-data-science-portfo-mlstreamlitappmyapp-csgkef.streamlit.app/](https://selna-data-science-portfolio-mcpd7cqkk77sjusthod8rz.streamlit.app/))


### 2. [Tidy Data Project: Mutant Moneyball](TidyData-Project/)
Through this project, I cleaned and explored a messy dataset of X-Men comic collection values. I reshaped the data from wide to long format with 'melt()', split combined column names with 'str.split()', cleaned dollar-formatted text into numbers, and handled missing values. I then summarized the tidy data with pivot tables, bar charts, and box plots. The main finding is that collection values fall steeply from the 1960s to the 1990s in every valuation source.

### 3. [Machine Learning Streamlit App](MLStreamlitApp/)

Through this project, I built an interactive app where anyone can train a machine learning model without writing code. You can use the sample Spotify dataset or upload your own CSV, pick which column to predict, and the app trains a decision tree (a regressor for number targets and a classifier for category targets). Sliders adjust the model's hyperparameters (`max_depth` and `min_samples_split`), and the model retrains each time. A grid search button suggests settings, and the app shows test metrics, including R² and MAE, or accuracy, precision, and recall, a chart, and a picture of the tree, all explained in plain language.

**Deployed app:** [open the deployed app](https://bselna-lab-selna-data-science-portfo-mlstreamlitappmyapp-csgkef.streamlit.app/)
**Project folder:** [MLStreamlitApp](MLStreamlitApp/)

## How These Projects Fit Together
My first project, the Streamlit app, shows that I can build an interactive tool that people can use and explore. The Tidy Data project covers the step that comes before any app or analysis, getting messy data into a tidy shape that is more easily used and trusted. The Machine Learning app adds two more skills to my portfolio: interactive Python, since users can upload data and change settings and see results update instantly, and model deployment, since the trained model runs in a public app on Streamlit Community Cloud that anyone can open with a link.

## Skills

| Area | Tools |
|---|---|
| Programming | Python |
| Data cleaning and analysis | pandas, tidy data principles |
| Machine learning | scikit-learn (decision trees, grid search) |
| Visualization | matplotlib, seaborn |
| App development | Streamlit |
| Version control | Git, GitHub |

