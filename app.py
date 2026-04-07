import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Load dataset
url = "https://raw.githubusercontent.com/selva86/datasets/master/BostonHousing.csv"
df = pd.read_csv(url)


# Features & target
X = df.drop('medv', axis=1)
y = df['medv']


# Train model
model = LinearRegression()
model.fit(X, y)

# ---------------- UI ---------------- #

st.title("🏠 House Price Predictor")
st.write("Predict house prices using Machine Learning")

st.info("Enter the house details and click predict")

# Input fields
st.subheader("Enter House Details")

rm = st.number_input("Number of Rooms", min_value=0.0)
lstat = st.number_input("Lower Income Population (%)", min_value=0.0)

# Prediction
if st.button("Predict Price"):
    input_data = [list(X.iloc[0])]
    input_data[0][5] = rm
    input_data[0][-1] = lstat

    prediction = model.predict(input_data)
    st.success(f"Estimated House Price: ${prediction[0]*1000:.2f}")

# Chart
st.subheader("Price Distribution")

fig, ax = plt.subplots()
ax.hist(y, bins=20)
st.pyplot(fig)
