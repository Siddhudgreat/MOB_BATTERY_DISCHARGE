import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression


# App Title
st.title("📱 Mobile Battery Discharge Prediction")


# Load dataset
data = pd.read_csv('battery_discharge_data.csv')


X = data[['Time_hours']]
y = data['Battery_percentage']


# Polynomial degree selection
degree = st.slider("Select Polynomial Degree", 2, 5, 2)


# Polynomial Features
poly = PolynomialFeatures(degree=degree)
X_poly = poly.fit_transform(X)


# Train model
model = LinearRegression()
model.fit(X_poly, y)


# User input
hours = st.number_input("Enter usage time (in hours)", min_value=0.0, max_value=10.0, step=0.1)


# Prediction
input_poly = poly.transform([[hours]])
prediction = model.predict(input_poly)


st.success(f"Estimated Battery Remaining: {prediction[0]:.2f}%")


# Plot
st.subheader("Battery Discharge Curve")
x_range = np.linspace(0, 10, 100).reshape(-1, 1)
x_range_poly = poly.transform(x_range)
y_pred = model.predict(x_range_poly)


plt.figure()
plt.scatter(X, y, label='Actual Data')
plt.plot(x_range, y_pred, label='Polynomial Fit')
plt.xlabel('Time (hours)')
plt.ylabel('Battery %')
plt.legend()


st.pyplot(plt)