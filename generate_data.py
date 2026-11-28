
import pandas as pd
import numpy as np
from pathlib import Path

# Generate reproducible synthetic data
np.random.seed(42)

# Number of patients
n = 1000

# Patient information
patient_ids = [f"P{i}" for i in range(1001, 1001 + n)]

ages = np.random.randint(18, 90, n)

genders = np.random.choice(
    ["Male", "Female"],
    n
)

blood_groups = np.random.choice(
    ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"],
    n
)

conditions = np.random.choice(
    ["Diabetes", "Hypertension", "Asthma",
     "Heart Disease", "Arthritis", "Obesity"],
    n
)

departments = np.random.choice(
    ["Cardiology", "Neurology", "Orthopedics",
     "General Medicine", "Pulmonology"],
    n
)

admission_types = np.random.choice(
    ["Emergency", "Elective", "Urgent"],
    n
)

insurance = np.random.choice(
    ["Provider A", "Provider B", "Provider C",
     "Provider D", "Self Pay"],
    n
)

# Generate admission dates
start_date = pd.Timestamp("2024-01-01")
end_date = pd.Timestamp("2025-12-31")

date_range = pd.date_range(start_date, end_date)

admission_dates = np.random.choice(date_range, n)

# Generate hospital stay duration
length_of_stay = np.random.randint(1, 15, n)

# Calculate discharge dates
discharge_dates = (
    pd.to_datetime(admission_dates)
    + pd.to_timedelta(length_of_stay, unit="D")
)

# Generate billing amounts
billing_amounts = np.random.randint(5000, 100001, n)

# Create DataFrame
df = pd.DataFrame({
    "Patient_ID": patient_ids,
    "Age": ages,
    "Gender": genders,
    "Blood_Group": blood_groups,
    "Medical_Condition": conditions,
    "Admission_Date": admission_dates,
    "Discharge_Date": discharge_dates,
    "Department": departments,
    "Admission_Type": admission_types,
    "Billing_Amount": billing_amounts,
    "Length_of_Stay": length_of_stay,
    "Insurance_Provider": insurance
})

# Create data folder if it doesn't exist
Path("data").mkdir(exist_ok=True)

# Save dataset as CSV
df.to_csv("data/healthcare_data.csv", index=False)

print("Healthcare dataset created successfully!")
print("Total patients:", len(df))
print("Dataset shape:", df.shape)
print(df.head())
