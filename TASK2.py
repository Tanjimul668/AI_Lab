import pandas as pd

file_path = "titanic.csv"  

df = pd.read_csv(file_path)
print("\nMissing Values:\n", df.isnull().sum())

# Survival count
survival_count = df['Survived'].sum()
print("\nTotal Survived (Pandas):", survival_count)

# Male vs Female count
sex_count = df['Sex'].value_counts()
print("\nMale vs Female Count:\n", sex_count)