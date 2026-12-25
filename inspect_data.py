import pandas as pd

# Load the original practice dataset
file_path = "data/original/practice-data.csv"

df = pd.read_csv(file_path)

# Display the first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# Display dataset dimensions
print("\nDATASET SHAPE")
print(df.shape)

# Display column information
print("\nDATASET INFORMATION")
df.info()

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check decision distribution
print("\nEXPECTED DECISION DISTRIBUTION")
print(df["expected_decision"].value_counts())