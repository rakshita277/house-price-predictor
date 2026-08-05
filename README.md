# House Price Predictor

A web app that predicts house prices from historical housing data, using a linear regression model built with Python and Scikit-learn, deployed with an interactive front end on Streamlit Cloud.

## Live Demo
https://house-price-predictor-yeqkwrknabqplygvb3qkyt.streamlit.app/

## Overview
- Trained a linear regression model on historical housing data to predict sale price.
- Performed data cleaning and feature selection to improve prediction accuracy.
- Built an interactive front end with Streamlit so users can input property details and get an instant price estimate.

## Tech Stack
- **Language:** Python
- **ML:** Scikit-learn, Pandas, NumPy
- **Frontend/Deployment:** Streamlit, Streamlit Cloud

## Dataset
Boston Housing dataset (`bostonhousing.csv`) — 506 records of housing data from the Boston area, with features such as number of rooms, crime rate, and distance to employment centers, used to predict median home value.

## How It Works
1. Input features (e.g. square footage, location, number of rooms) are collected via the Streamlit UI.
2. The trained regression model processes the inputs and outputs a predicted price.
3. [Add any preprocessing steps specific to your pipeline, e.g. scaling, encoding categorical features]

## Running Locally
```bash
git clone https://github.com/rakshita277/house-price-predictor.git
cd house-price-predictor
pip install -r requirements.txt
streamlit run app.py
```

## Results
Achieved an R² score of 0.67 and a Mean Absolute Error (MAE) of $3,189 on held-out test data (80/20 train-test split).

## Author
M Rakshita — [LinkedIn](https://linkedin.com/in/m-rakshitha-0a1400260)
