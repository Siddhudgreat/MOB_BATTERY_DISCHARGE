import numpy as np
import pandas as pd


# Set random seed for reproducibility
np.random.seed(42)


# Time in hours (0 to 10 hours)
time = np.linspace(0, 10, 100)


# Non-linear battery discharge pattern (polynomial nature)
battery_percentage = 100 - (2 * time**2 + 3 * time) + np.random.normal(0, 2, 100)


# Battery percentage should not go below 0
battery_percentage = np.clip(battery_percentage, 0, 100)


# Create DataFrame
data = pd.DataFrame({
'Time_hours': time,
'Battery_percentage': battery_percentage
})


# Save dataset
data.to_csv('battery_discharge_data.csv', index=False)


print("Non-linear battery discharge data generated successfully")