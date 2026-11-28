
import pandas as pd

# Step 1: Load original dataset
df = pd.read_csv("data/healthcare_data.csv")

print("Original dataset shape:", df.shape)

# Step 2: Check missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Step 3: Remove duplicate records
df = df.drop_duplicates()

# Step 4: Convert date columns into datetime format
df["Admission_Date"] = pd.to_datetime(
    df["Admission_Date"],
    errors="coerce"
)

df["Discharge_Date"] = pd.to_datetime(
    df["Discharge_Date"],
    errors="coerce"
)

# Step 5: Check invalid values
print("\nInvalid ages:", (~df["Age"].between(0, 120)).sum())

print("\nInvalid billing amounts:",
      (df["Billing_Amount"] < 0).sum())

print("\nInvalid hospital stays:",
      (df["Length_of_Stay"] <= 0).sum())

# Step 6: Check date consistency
invalid_dates = (
    df["Discharge_Date"] < df["Admission_Date"]
).sum()

print("\nInvalid date records:", invalid_dates)

# Step 7: Check missing values after date conversion
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Step 8: Save cleaned dataset
df.to_csv("data/cleaned_healthcare_data.csv", index=False)

print("\nData cleaning completed successfully!")
print("Final dataset shape:", df.shape)
