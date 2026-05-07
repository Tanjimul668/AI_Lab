import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("titanic.csv")

# Convert Age column to NumPy array
age_array = df['Age'].dropna().to_numpy()

# Calculations
mean_age = np.mean(age_array)
std_age = np.std(age_array)

print("Mean Age:", mean_age)
print("Standard Deviation:", std_age)