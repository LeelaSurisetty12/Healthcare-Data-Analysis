# 🏥 Healthcare Data Analysis Dashboard

An interactive Healthcare Analytics Dashboard built using Python, Pandas, NumPy, Matplotlib, Seaborn, and Streamlit to analyze patient demographics, medical conditions, hospital admissions, and billing information.

## 🚀 Live Demo

**[View Healthcare Analytics Dashboard](https://leela-healthcare-dashboard.streamlit.app/)**

## 📌 Project Overview

This project focuses on analyzing healthcare data to identify meaningful patterns and generate insights about hospital operations and patient demographics.

The project uses a synthetic dataset containing 1,000 patient records and 12 attributes.

It includes data generation, data cleaning, exploratory data analysis (EDA), data visualization, and an interactive dashboard.

## 🎯 Project Objectives

- Analyze patient demographics such as age and gender.
- Understand the distribution of different medical conditions.
- Analyze department-wise patient admissions.
- Calculate average hospital billing amounts.
- Examine hospital length of stay.
- Identify monthly patient admission trends.
- Present healthcare insights through interactive visualizations.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Streamlit | Interactive dashboard |
| Git | Version control |
| GitHub | Source code hosting |
| Streamlit Community Cloud | Dashboard deployment |

## 📊 Project Features

### 1. Data Generation
- Generated a synthetic healthcare dataset.
- Created 1,000 patient records.
- Included 12 healthcare-related attributes.

### 2. Data Cleaning
- Checked missing values.
- Checked invalid patient ages.
- Validated billing amounts.
- Validated hospital stays.
- Checked admission and discharge dates.
- Removed invalid records where applicable.

### 3. Exploratory Data Analysis
- Gender distribution.
- Age group distribution.
- Medical condition distribution.
- Department-wise patient count.
- Average billing amount.
- Average length of hospital stay.
- Monthly patient admissions.

### 4. Interactive Dashboard
- Gender filters.
- Medical condition filters.
- Department filters.
- Patient age range filter.
- Hospital overview and KPI metrics.
- Patient demographic visualizations.
- Medical condition analysis.
- Department-wise billing analysis.
- Monthly admission trends.
- Key business insights.

## 📈 Key Findings

Based on the generated dataset:

| Metric | Result |
|---|---:|
| Total Patients | 1,000 |
| Average Patient Age | 52.9 years |
| Total Billing Amount | 51,133,905 |
| Average Length of Stay | 7.4 days |
| Male Patients | 503 |
| Female Patients | 497 |
| Most Common Medical Condition | Heart Disease |
| Department with Most Patients | Cardiology |
| Highest Average Billing Department | Pulmonology |
| Peak Admission Month | June 2025 |

## 📁 Project Structure

```text
Healthcare-Data-Analysis/
│
├── .streamlit/
│   └── config.toml
│
├── charts/
│   ├── age_distribution.png
│   ├── department_analysis.png
│   ├── gender_distribution.png
│   ├── medical_conditions.png
│   └── monthly_admissions.png
│
├── data/
│   ├── healthcare_data.csv
│   └── cleaned_healthcare_data.csv
│
├── notebooks/
│
├── app.py
├── generate_data.py
├── data_analysis.py
├── data_cleaning.py
├── eda_analysis.py
├── visualization.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/LeelaSurisetty12/Healthcare-Data-Analysis.git
```

### Step 2: Navigate to the project directory

```bash
cd Healthcare-Data-Analysis
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser at:

```text
http://localhost:8501
```

## 👩‍💻 Author

**Leela Surisetty**

- GitHub: [LeelaSurisetty12](https://github.com/LeelaSurisetty12)
- Project: [Healthcare Data Analysis](https://github.com/LeelaSurisetty12/Healthcare-Data-Analysis)
- Live Dashboard: [Healthcare Analytics Dashboard](https://leela-healthcare-dashboard.streamlit.app/)

## 📌 Disclaimer

This project uses a synthetic healthcare dataset created for educational and analytical purposes. It does not contain real patient medical records and is not intended for clinical decision-making.

---

⭐ If you find this project useful, consider giving the repository a star!