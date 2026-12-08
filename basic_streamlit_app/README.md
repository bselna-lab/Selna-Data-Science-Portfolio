# My Basic Streamlit App: 🏀 NBA Player Stats Compared

## Overview
A basic Streamlit app for exploring and comparing the statistics of two NBA players, using data from the 1996-97 through 2022-23 seasons.
**Live app:** [Open the deployed app](https://selna-data-science-portfolio-mcpd7cqkk77sjusthod8rz.streamlit.app/)

## How to Use the App
1. **Pick a team** for Player 1 and for Player 2.
2. **Pick a player** from each team. The player list updates to match the team you chose.
3. **Use the season slider** to choose a range of seasons. Players with only one season skip the slider.
4. **Compare the results.** Each player gets an information table, summary metrics (total games played and average points, rebounds, and assists), and a bar chart of those averages by season.

## Instructions for Running Locally
1. Clone the repo: `git clone https://github.com/bselna-lab/Selna-Data-Science-Portfolio.git`
2. Go to the folder: `cd Selna-Data-Science-Portfolio/basic_streamlit_app.`
3. Install libraries: `pip install -r requirements.txt`
4. Run: `streamlit run NBA_app.py`

## Dataset
`NBA_app_data.csv` has 12,844 rows, with one row per player per season. Columns include team, age, height, weight, college, country, draft information, games played, points, rebounds, and assists.

**Source:** [https://www.kaggle.com/datasets/justinas/nba-players-data]

## Tools Used
Python, pandas, Streamlit
