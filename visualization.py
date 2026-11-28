
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv(
    "data/cleaned_healthcare_data.csv",
    parse_dates=["Admission_Date", "Discharge_Date"]
)

# Set chart style
sns.set_theme(style="whitegrid")

# Create folder to save charts
Path("charts").mkdir(exist_ok=True)


# CHART 1: Gender Distribution
gender_counts = df["Gender"].value_counts()

plt.figure(figsize=(7, 5))
plt.pie(
    gender_counts,
    labels=gender_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Patient Gender Distribution")
plt.savefig("charts/gender_distribution.png", bbox_inches="tight")
plt.show()


# CHART 2: Age Group Distribution
df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 18, 35, 50, 65, 120],
    labels=["18", "19-35", "36-50", "51-65", "Above 65"]
)

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Age_Group",
    order=["18", "19-35", "36-50", "51-65", "Above 65"]
)

plt.title("Patient Age Group Distribution")
plt.xlabel("Age Group")
plt.ylabel("Number of Patients")
plt.savefig("charts/age_distribution.png", bbox_inches="tight")
plt.show()


# CHART 3: Medical Condition Distribution
plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    y="Medical_Condition",
    order=df["Medical_Condition"].value_counts().index
)

plt.title("Medical Condition Distribution")
plt.xlabel("Number of Patients")
plt.ylabel("Medical Condition")
plt.savefig("charts/medical_conditions.png", bbox_inches="tight")
plt.show()


# CHART 4: Department-wise Patient Count
plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x="Department",
    order=df["Department"].value_counts().index
)

plt.title("Department-wise Patient Count")
plt.xlabel("Hospital Department")
plt.ylabel("Number of Patients")
plt.xticks(rotation=25)
plt.savefig("charts/department_analysis.png", bbox_inches="tight")
plt.show()


# CHART 5: Monthly Admission Trends
monthly_admissions = (
    df.set_index("Admission_Date")
    .resample("ME")
    .size()
)

plt.figure(figsize=(12, 5))

monthly_admissions.plot(marker="o")

plt.title("Monthly Patient Admission Trends")
plt.xlabel("Month")
plt.ylabel("Number of Admissions")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/monthly_admissions.png", bbox_inches="tight")
plt.show()

print("All visualizations created successfully!")
