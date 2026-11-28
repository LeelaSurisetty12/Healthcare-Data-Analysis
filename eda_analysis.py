
import pandas as pd

# Load cleaned healthcare dataset
df = pd.read_csv(
    "data/cleaned_healthcare_data.csv",
    parse_dates=["Admission_Date", "Discharge_Date"]
)

# 1. Total patients
print("\nTOTAL PATIENTS")
print(len(df))

# 2. Gender distribution
print("\nGENDER DISTRIBUTION")
print(df["Gender"].value_counts())

# 3. Age group analysis
df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 18, 35, 50, 65, 120],
    labels=["0-18", "19-35", "36-50", "51-65", "Above 65"]
)

print("\nAGE GROUP DISTRIBUTION")
print(df["Age_Group"].value_counts().sort_index())

# 4. Most common medical conditions
print("\nMEDICAL CONDITION DISTRIBUTION")
print(df["Medical_Condition"].value_counts())

# 5. Department-wise patient count
print("\nDEPARTMENT-WISE PATIENT COUNT")
print(df["Department"].value_counts())

# 6. Average billing amount
print("\nAVERAGE BILLING AMOUNT")
print(df["Billing_Amount"].mean())

# 7. Department-wise average billing
print("\nAVERAGE BILLING BY DEPARTMENT")
print(
    df.groupby("Department")["Billing_Amount"]
    .mean()
    .round(2)
)

# 8. Average hospital stay
print("\nAVERAGE LENGTH OF STAY")
print(df["Length_of_Stay"].mean())

# 9. Monthly patient admissions
df["Admission_Month"] = (
    df["Admission_Date"].dt.to_period("M")
)

print("\nMONTHLY PATIENT ADMISSIONS")
print(df.groupby("Admission_Month").size())

# 10. Total hospital billing
print("\nTOTAL BILLING AMOUNT")
print(df["Billing_Amount"].sum())

print("\nEDA COMPLETED SUCCESSFULLY!")
