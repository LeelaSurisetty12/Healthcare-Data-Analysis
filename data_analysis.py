
import pandas as pd

# Step 1: Load the healthcare dataset
df = pd.read_csv("data/healthcare_data.csv")

# Step 2: Display first 5 records
print("\nFIRST 5 PATIENT RECORDS")
print(df.head())

# Step 3: Display last 5 records
print("\nLAST 5 PATIENT RECORDS")
print(df.tail())

# Step 4: Check number of rows and columns
print("\nDATASET SHAPE")
print(df.shape)

# Step 5: Display column names
print("\nCOLUMN NAMES")
print(df.columns)

# Step 6: Understand data types
print("\nDATASET INFORMATION")
df.info()

# Step 7: Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Step 8: Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Step 9: Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())
