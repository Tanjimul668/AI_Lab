import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("titanic.csv")

# Survival by gender
survival_gender = df.groupby(['Sex', 'Survived']).size().unstack()
survival_gender.plot(kind='bar')
plt.title("Survival Count by Gender")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.show()

# Age histogram
df['Age'].dropna().plot(kind='hist', bins=20)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.show()

# Pie chart survival
df['Survived'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Survival Percentage")
plt.ylabel("")
plt.show()

# Survival by class
df.groupby('Pclass')['Survived'].sum().plot(kind='bar')
plt.title("Survival by Class")
plt.xlabel("Class")
plt.ylabel("Survived Count")
plt.show()