import sys
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
try:
	df = pd.read_csv("Unemployment.csv")
except pd.errors.EmptyDataError:
	print("Error: 'Unemployment.csv' is empty or has no columns. Please provide a valid CSV file with headers and data.")
	sys.exit(1)
except FileNotFoundError:
	print("Error: 'Unemployment.csv' not found. Make sure it's in the same folder as this script.")
	sys.exit(1)

# Display basic information
print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

# Clean column names
df.columns = df.columns.str.strip()

print("\nColumn Names:")
print(df.columns)

if df.empty:
	print("The dataset is empty after loading. Nothing to plot.")
	sys.exit(1)

# Create a simple visualization
plt.figure(figsize=(10,5))

# This line may need adjustment based on your actual column names
try:
	sns.histplot(df.iloc[:, -1], bins=20, kde=True)
except Exception as e:
	print("Plotting error:", e)
	print("Check that the last column in the CSV is numeric. Column names:", list(df.columns))
	sys.exit(1)

plt.title("Unemployment Data Distribution")
plt.xlabel("Value")
plt.ylabel("Count")

plt.savefig("unemployment_distribution.png")
plt.show()