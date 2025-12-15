"""
Polynomial Regression Explanation:


Polynomial Regression is an extension of Linear Regression.
When the relationship between input and output is non-linear,
polynomial terms (x², x³, etc.) are added to the model.


In this project:
- Input (X): Time in hours
- Output (Y): Battery percentage


The battery does not discharge linearly.
Initially it drops slowly, later faster.
Polynomial Regression fits this curved pattern better.


Steps involved:
1. Convert input X into polynomial features
2. Apply Linear Regression on transformed features
3. Predict battery percentage


This is useful in:
- Battery health analysis
- Power consumption modeling
- Mobile performance optimization
"""


print("Polynomial Regression explanation file")