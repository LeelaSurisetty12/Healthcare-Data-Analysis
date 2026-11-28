
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Healthcare Analytics",
    page_icon="🏥",
    layout="wide"
)

# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main {
    background-color: #0B1120;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stMetric"] {
    background-color: #162238;
    border: 1px solid #263B59;
    padding: 22px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #94A3B8;
}

[data-testid="stMetricValue"] {
    color: #38BDF8;
}

h1 {
    color: #F1F5F9;
}

h2, h3 {
    color: #E2E8F0;
}

section[data-testid="stSidebar"] {
    background-color: #111C30;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #263B59;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. LOAD DATA
# ==========================================

@st.cache_data
def load_data():

    df = pd.read_csv(
        "data/cleaned_healthcare_data.csv",
        parse_dates=["Admission_Date", "Discharge_Date"]
    )

    return df


df = load_data()


# ==========================================
# 4. DASHBOARD HEADER
# ==========================================

st.title("🏥 Healthcare Analytics Dashboard")

st.markdown(
    "### Hospital Performance and Patient Insights"
)

st.caption(
    "Explore patient demographics, medical conditions, "
    "hospital departments and billing patterns."
)

st.divider()


# ==========================================
# 5. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Dashboard Controls")

st.sidebar.markdown("Filter patient records below.")

gender = st.sidebar.multiselect(
    "Gender",
    options=sorted(df["Gender"].unique()),
    default=sorted(df["Gender"].unique())
)

conditions = st.sidebar.multiselect(
    "Medical Condition",
    options=sorted(df["Medical_Condition"].unique()),
    default=sorted(df["Medical_Condition"].unique())
)

departments = st.sidebar.multiselect(
    "Department",
    options=sorted(df["Department"].unique()),
    default=sorted(df["Department"].unique())
)

age_range = st.sidebar.slider(
    "Patient Age Range",
    int(df["Age"].min()),
    int(df["Age"].max()),
    (
        int(df["Age"].min()),
        int(df["Age"].max())
    )
)

st.sidebar.divider()

st.sidebar.caption(
    "Healthcare Analytics | Educational Project"
)


# ==========================================
# 6. FILTER DATA
# ==========================================

filtered_df = df[
    (df["Gender"].isin(gender)) &
    (df["Medical_Condition"].isin(conditions)) &
    (df["Department"].isin(departments)) &
    (df["Age"].between(age_range[0], age_range[1]))
].copy()


# ==========================================
# 7. KPI METRICS
# ==========================================

st.subheader("Hospital Overview")

col1, col2, col3, col4 = st.columns(4)

total_patients = len(filtered_df)

average_age = (
    filtered_df["Age"].mean()
    if total_patients else 0
)

total_billing = filtered_df["Billing_Amount"].sum()

average_stay = (
    filtered_df["Length_of_Stay"].mean()
    if total_patients else 0
)

col1.metric(
    "Total Patients",
    f"{total_patients:,}"
)

col2.metric(
    "Average Age",
    f"{average_age:.1f} years"
)

col3.metric(
    "Total Billing",
    f"{total_billing:,.0f}"
)

col4.metric(
    "Average Stay",
    f"{average_stay:.1f} days"
)


# ==========================================
# 8. CHART SETTINGS
# ==========================================

sns.set_theme(style="darkgrid")

BACKGROUND = "#162238"
TEXT_COLOR = "#F1F5F9"


def style_chart(fig, ax, title, xlabel, ylabel):

    fig.patch.set_facecolor(BACKGROUND)
    ax.set_facecolor(BACKGROUND)

    ax.set_title(
        title,
        color=TEXT_COLOR,
        fontsize=13,
        fontweight="bold",
        pad=15
    )

    ax.set_xlabel(xlabel, color=TEXT_COLOR)
    ax.set_ylabel(ylabel, color=TEXT_COLOR)

    ax.tick_params(colors=TEXT_COLOR)

    ax.grid(
        True,
        alpha=0.15
    )

    for spine in ax.spines.values():
        spine.set_color("#263B59")


# ==========================================
# 9. CHECK FILTERED DATA
# ==========================================

if filtered_df.empty:

    st.warning(
        "No records found. Please adjust your filters."
    )

else:

    # ======================================
    # 10. PATIENT DEMOGRAPHICS
    # ======================================

    
    # ======================================
    # KEY BUSINESS INSIGHTS
    # ======================================

    st.divider()

    st.subheader("Key Business Insights")

    col1, col2 = st.columns(2)

    # Most common medical condition

    condition_counts = (
        filtered_df["Medical_Condition"]
        .value_counts()
    )

    top_condition = condition_counts.idxmax()

    # Department with most patients

    department_counts = (
        filtered_df["Department"]
        .value_counts()
    )

    top_department = department_counts.idxmax()

    # Department with highest average billing

    department_billing = (
        filtered_df.groupby("Department")["Billing_Amount"]
        .mean()
    )

    highest_billing_department = (
        department_billing.idxmax()
    )

    # Month with highest admissions

    monthly_admissions = (
        filtered_df.groupby(
            filtered_df["Admission_Date"].dt.to_period("M")
        )
        .size()
    )

    peak_month = monthly_admissions.idxmax()

    # Display insights

    with col1:

        st.info(
            f"Most Common Medical Condition: "
            f"**{top_condition}**"
        )

        st.info(
            f"Department with Most Patients: "
            f"**{top_department}**"
        )

    with col2:

        st.info(
            f"Highest Average Billing Department: "
            f"**{highest_billing_department}**"
        )

        st.info(
            f"Peak Admission Month: "
            f"**{peak_month}**"
        )



    # ======================================
    # 11. MEDICAL CONDITION ANALYSIS
    # ======================================

    st.divider()

    st.subheader("Medical Condition Analysis")

    condition_counts = (
        filtered_df["Medical_Condition"]
        .value_counts()
        .sort_values()
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.barplot(
        x=condition_counts.values,
        y=condition_counts.index,
        ax=ax
    )

    style_chart(
        fig, ax,
        "Patients by Medical Condition",
        "Number of Patients",
        "Medical Condition"
    )

    st.pyplot(fig)
    plt.close(fig)


    # ======================================
    # 12. DEPARTMENT ANALYSIS
    # ======================================

    st.divider()

    st.subheader("Department Performance")

    col1, col2 = st.columns(2)

    with col1:

        department_counts = (
            filtered_df["Department"]
            .value_counts()
            .sort_values()
        )

        fig, ax = plt.subplots(figsize=(7, 5))

        sns.barplot(
            x=department_counts.values,
            y=department_counts.index,
            ax=ax
        )

        style_chart(
            fig, ax,
            "Department-wise Patients",
            "Patients",
            "Department"
        )

        st.pyplot(fig)
        plt.close(fig)

    with col2:

        billing_data = (
            filtered_df.groupby("Department")["Billing_Amount"]
            .mean()
            .sort_values()
        )

        fig, ax = plt.subplots(figsize=(7, 5))

        sns.barplot(
            x=billing_data.values,
            y=billing_data.index,
            ax=ax
        )

        style_chart(
            fig, ax,
            "Average Billing by Department",
            "Average Billing",
            "Department"
        )

        st.pyplot(fig)
        plt.close(fig)


    # ======================================
    # 13. MONTHLY ADMISSION TRENDS
    # ======================================

    st.divider()

    st.subheader("Monthly Admission Trends")

    monthly_data = (
        filtered_df.groupby(
            filtered_df["Admission_Date"].dt.to_period("M")
        )
        .size()
    )

    monthly_data.index = monthly_data.index.astype(str)

    fig, ax = plt.subplots(figsize=(12, 5))

    ax.plot(
        monthly_data.index,
        monthly_data.values,
        marker="o",
        linewidth=2
    )

    style_chart(
        fig, ax,
        "Monthly Patient Admissions",
        "Month",
        "Number of Admissions"
    )

    ax.tick_params(axis="x", rotation=45)

    fig.tight_layout()

    st.pyplot(fig)
    plt.close(fig)


    # ======================================
    # 14. PATIENT RECORDS
    # ======================================

    st.divider()

    st.subheader("Patient Records")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )


    # ======================================
    # 15. DOWNLOAD DATA
    # ======================================

    csv_data = filtered_df.to_csv(index=False)

    st.download_button(
        label="📥 Download Filtered Patient Data",
        data=csv_data,
        file_name="healthcare_patient_data.csv",
        mime="text/csv"
    )


# ==========================================
# 16. FOOTER
# ==========================================

st.divider()

st.caption(
    "Healthcare Analytics Dashboard | "
    "Python | Pandas | NumPy | Streamlit | "
    "Matplotlib | Seaborn | Synthetic Dataset"
)


# ======================================
# 17. ADVANCED HEALTHCARE ANALYTICS
# ======================================

st.divider()

st.header("Advanced Healthcare Analytics")

# --------------------------------------
# A. BILLING BY MEDICAL CONDITION
# --------------------------------------

st.subheader("Average Billing by Medical Condition")

billing_by_condition = (
    filtered_df.groupby("Medical_Condition")["Billing_Amount"]
    .mean()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots(figsize=(10, 5))

sns.barplot(
    x=billing_by_condition.values,
    y=billing_by_condition.index,
    ax=ax
)

style_chart(
    fig,
    ax,
    "Average Hospital Billing by Condition",
    "Average Billing Amount",
    "Medical Condition"
)

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)


# --------------------------------------
# B. HOSPITAL STAY BY DEPARTMENT
# --------------------------------------

st.subheader("Average Hospital Stay by Department")

stay_by_department = (
    filtered_df.groupby("Department")["Length_of_Stay"]
    .mean()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots(figsize=(10, 5))

sns.barplot(
    x=stay_by_department.values,
    y=stay_by_department.index,
    ax=ax
)

style_chart(
    fig,
    ax,
    "Average Length of Stay by Department",
    "Average Stay (Days)",
    "Department"
)

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)


# --------------------------------------
# C. CORRELATION ANALYSIS
# --------------------------------------

st.subheader("Patient Data Correlation Analysis")

numerical_data = filtered_df[
    ["Age", "Billing_Amount", "Length_of_Stay"]
]

correlation_matrix = numerical_data.corr()

fig, ax = plt.subplots(figsize=(8, 5))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    ax=ax
)

ax.set_title(
    "Correlation Between Healthcare Variables",
    color=TEXT_COLOR,
    fontsize=13,
    fontweight="bold"
)

fig.patch.set_facecolor(BACKGROUND)
ax.set_facecolor(BACKGROUND)

ax.tick_params(colors=TEXT_COLOR)

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)


# --------------------------------------
# D. INSURANCE PROVIDER ANALYSIS
# --------------------------------------

st.subheader("Insurance Provider Analysis")

insurance_counts = (
    filtered_df["Insurance_Provider"]
    .value_counts()
)

fig, ax = plt.subplots(figsize=(10, 5))

sns.barplot(
    x=insurance_counts.index,
    y=insurance_counts.values,
    ax=ax
)

style_chart(
    fig,
    ax,
    "Patients by Insurance Provider",
    "Insurance Provider",
    "Number of Patients"
)

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)
