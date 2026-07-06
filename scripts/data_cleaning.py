import pandas as pd

# Load Dataset
df = pd.read_csv("../data/phishing_dataset.csv")

print(df.columns.tolist())
print("Original Shape:", df.shape)

# Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove Duplicates
df = df.drop_duplicates()

print("\nShape After Removing Duplicates:")
print(df.shape)

# Save Cleaned Dataset
df.to_csv("../data/cleaned_phishing_dataset.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")