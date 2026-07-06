import pandas as pd

df = pd.read_csv("../data/cleaned_phishing_dataset.csv")

print("\nDataset Information")
print(df.info())

print("\nStatistical Summary")
print(df.describe())

print("\nPhishing vs Legitimate Websites")

print(df['Result'].value_counts())