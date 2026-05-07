import pandas as pd

# Load dataset
df = pd.read_csv("titanic.csv")

# Who survived more (male or female)
gender_survival = df.groupby('Sex')['Survived'].sum()
print("Survival by Gender:\n", gender_survival)

# Which class has highest survival
class_survival = df.groupby('Pclass')['Survived'].sum()
print("\nSurvival by Class:\n", class_survival)

# Age effect
survived_age = df[df['Survived'] == 1]['Age'].mean()
not_survived_age = df[df['Survived'] == 0]['Age'].mean()

print("\nAverage Age (Survived):", survived_age)
print("Average Age (Not Survived):", not_survived_age)

print("\nConclusion:")
print("1. Females survived more than males.")
print("2. 1st class had highest survival.")
print("3. Younger passengers had better survival chance.")