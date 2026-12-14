import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="HR Workforce Analytics",
    page_icon="📊",
    layout="wide"
)

# Dashboard styling
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fb;
    color: #172b4d;
}
[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #dce4ed;
    border-radius: 12px;
    padding: 18px;
    box-shadow: 0 2px 5px rgba(0,0,0,0.05);
}
[data-testid="stMetricValue"] {
    color: #1768ac;
}
[data-testid="stSidebar"] {
    background-color: #eaf0f7;
}
h1, h2, h3 {
    color: #172b4d;
}
</style>
""", unsafe_allow_html=True)

# Load the cleaned dataset from Week 1
BASE = Path(__file__).resolve().parent

@st.cache_data
def load_data():
    data = pd.read_csv(BASE / "hr_cleaned.csv")
    data["Join_Date"] = pd.to_datetime(
        data["Join_Date"], errors="coerce"
    )
    return data

df = load_data()

# Validate required columns
required_columns = [
    "Employee_ID", "Department", "Age",
    "Monthly_Salary_INR", "Performance_Rating",
    "Join_Date", "Employment_Status"
]

missing = [
    col for col in required_columns
    if col not in df.columns
]

if missing:
    st.error(f"Missing columns: {missing}")
    st.stop()

# Common chart colors
BLUE = "#1768ac"
TEAL = "#258e85"
ORANGE = "#e6a05b"
PURPLE = "#8174bb"

def show_chart(fig):
    fig.update_layout(
        template="plotly_white",
        font=dict(size=13, color="#172b4d"),
        paper_bgcolor="white",
        plot_bgcolor="white",
        margin=dict(l=40, r=30, t=60, b=40),
        title_font_size=18
    )
    st.plotly_chart(fig, width="stretch")

# Dashboard heading
st.title("HR Workforce Analytics Dashboard")
st.markdown(
    "Week 3 | Data Visualization and Reporting"
)
st.caption(
    "An interactive analysis of simulated employee "
    "data prepared during Weeks 1 and 2."
)

# Sidebar filters
st.sidebar.header("Dashboard Filters")

departments = sorted(df["Department"].unique())
statuses = sorted(df["Employment_Status"].unique())

if st.sidebar.button("Reset All Filters"):
    for key in ["dept", "status", "age", "salary"]:
        st.session_state.pop(key, None)

selected_dept = st.sidebar.multiselect(
    "Department",
    departments,
    default=departments,
    key="dept"
)

selected_status = st.sidebar.multiselect(
    "Employment Status",
    statuses,
    default=statuses,
    key="status"
)

age_range = st.sidebar.slider(
    "Employee Age",
    int(df["Age"].min()),
    int(df["Age"].max()),
    (
        int(df["Age"].min()),
        int(df["Age"].max())
    ),
    key="age"
)

salary_range = st.sidebar.slider(
    "Monthly Salary (INR)",
    int(df["Monthly_Salary_INR"].min()),
    int(df["Monthly_Salary_INR"].max()),
    (
        int(df["Monthly_Salary_INR"].min()),
        int(df["Monthly_Salary_INR"].max())
    ),
    key="salary"
)

# Apply filters
filtered = df[
    df["Department"].isin(selected_dept)
    & df["Employment_Status"].isin(selected_status)
    & df["Age"].between(*age_range)
    & df["Monthly_Salary_INR"].between(*salary_range)
].copy()

st.sidebar.divider()
st.sidebar.write(
    f"Showing {len(filtered)} of {len(df)} records"
)

if filtered.empty:
    st.warning(
        "No employee records match the selected filters."
    )
    st.stop()

# Calculate dynamic KPIs
total = len(filtered)

active = (
    filtered["Employment_Status"] == "Active"
).sum()

exited = (
    filtered["Employment_Status"] == "Exited"
).sum()

exited_share = exited / total * 100

avg_salary = filtered["Monthly_Salary_INR"].mean()
avg_performance = filtered["Performance_Rating"].mean()
avg_age = filtered["Age"].mean()

# KPI cards
c1, c2, c3 = st.columns(3)

c1.metric("Employee Records", total)
c2.metric("Active Employees", int(active))
c3.metric("Exited Employees", int(exited))

c4, c5, c6 = st.columns(3)

c4.metric("Average Monthly Salary", f"₹{avg_salary:,.0f}")
c5.metric("Average Performance", f"{avg_performance:.2f}/5")
c6.metric("Average Age", f"{avg_age:.2f} years")

st.caption(
    f"Exited share in the selected records: "
    f"{exited_share:.2f}%. "
    "This is not an annual attrition rate."
)

st.divider()

# Dashboard navigation
tab1, tab2, tab3, tab4 = st.tabs([
    "Workforce Overview",
    "Salary and Performance",
    "HR Insights",
    "Data Explorer"
])

# TAB 1: Workforce overview
with tab1:

    st.header("Workforce Overview")

    col1, col2 = st.columns(2)

    with col1:
        counts = (
            filtered["Department"]
            .value_counts()
            .reset_index()
        )
        counts.columns = ["Department", "Employees"]

        fig = px.bar(
            counts,
            x="Department",
            y="Employees",
            text="Employees",
            title="Employee Distribution by Department",
            color_discrete_sequence=[BLUE]
        )

        fig.update_traces(textposition="outside")
        show_chart(fig)

        largest = counts.iloc[0]

        st.caption(
            f"{largest['Department']} has the largest "
            f"selected group with {largest['Employees']} records."
        )

    with col2:
        status_counts = (
            filtered["Employment_Status"]
            .value_counts()
            .reset_index()
        )
        status_counts.columns = ["Status", "Employees"]

        fig = px.pie(
            status_counts,
            names="Status",
            values="Employees",
            hole=0.55,
            title="Employment Status Distribution",
            color="Status",
            color_discrete_map={
                "Active": BLUE,
                "Exited": ORANGE
            }
        )

        fig.update_traces(textinfo="label+percent")
        show_chart(fig)

        st.caption(
            "Shows the proportion of active and exited "
            "records within the current selection."
        )

    col3, col4 = st.columns(2)

    with col3:
        fig = px.histogram(
            filtered,
            x="Age",
            nbins=10,
            title="Employee Age Distribution",
            color_discrete_sequence=[TEAL]
        )

        fig.update_layout(
            xaxis_title="Age (Years)",
            yaxis_title="Employee Count",
            bargap=0.05
        )

        show_chart(fig)

        st.caption(
            f"The average age in the selected group "
            f"is {avg_age:.2f} years."
        )

    with col4:
        hiring = (
            filtered.dropna(subset=["Join_Date"])
            .assign(
                Joining_Year=lambda x: x["Join_Date"].dt.year
            )
            .groupby("Joining_Year")
            .size()
            .reset_index(name="Employees")
        )

        fig = px.bar(
            hiring,
            x="Joining_Year",
            y="Employees",
            text="Employees",
            title="Employee Records by Joining Year",
            color_discrete_sequence=[PURPLE]
        )

        fig.update_xaxes(dtick=1)
        show_chart(fig)

        st.caption(
            "Joining-year distribution of available records, "
            "not a complete historical hiring trend."
        )

# TAB 2: Salary and performance
with tab2:

    st.header("Compensation and Performance")

    department_summary = filtered.groupby(
        "Department", as_index=False
    ).agg(
        Employees=("Employee_ID", "count"),
        Average_Salary=("Monthly_Salary_INR", "mean"),
        Average_Performance=("Performance_Rating", "mean")
    )

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            department_summary.sort_values("Average_Salary"),
            x="Average_Salary",
            y="Department",
            orientation="h",
            title="Average Salary by Department",
            hover_data=["Employees"],
            color_discrete_sequence=[TEAL]
        )

        fig.update_layout(
            xaxis_title="Average Monthly Salary (INR)"
        )

        show_chart(fig)

        st.caption(
            "Compare compensation levels while considering "
            "department size, job roles and seniority."
        )

    with col2:
        fig = px.bar(
            department_summary.sort_values(
                "Average_Performance"
            ),
            x="Average_Performance",
            y="Department",
            orientation="h",
            title="Average Performance by Department",
            hover_data=["Employees"],
            color_discrete_sequence=[PURPLE]
        )

        fig.update_xaxes(range=[0, 5])
        show_chart(fig)

        st.caption(
            "Ratings are measured on a scale of 1 to 5. "
            "Department differences are descriptive."
        )

    col3, col4 = st.columns(2)

    with col3:
        fig = px.box(
            filtered,
            x="Department",
            y="Monthly_Salary_INR",
            title="Salary Distribution by Department",
            color_discrete_sequence=[BLUE],
            points="outliers"
        )

        fig.update_layout(
            yaxis_title="Monthly Salary (INR)"
        )

        show_chart(fig)

        st.caption(
            "Box plots show salary variation, median "
            "and potential unusual values."
        )

    with col4:
        fig = px.scatter(
            filtered,
            x="Monthly_Salary_INR",
            y="Performance_Rating",
            color="Department",
            hover_data=["Employee_ID", "Age"],
            title="Salary vs Performance Rating",
            opacity=0.75
        )

        fig.update_layout(
            xaxis_title="Monthly Salary (INR)",
            yaxis_title="Performance Rating"
        )

        fig.update_yaxes(dtick=1)
        show_chart(fig)

        st.caption(
            "Each point represents an employee record. "
            "Association does not establish causation."
        )

    # Correlation heatmap
    metrics = [
        "Age",
        "Monthly_Salary_INR",
        "Performance_Rating"
    ]

    corr = filtered[metrics].corr()

    if corr.notna().any().any():
        fig = px.imshow(
            corr,
            text_auto=".2f",
            color_continuous_scale="RdBu_r",
            zmin=-1,
            zmax=1,
            title="Correlation Between HR Metrics",
            aspect="auto"
        )

        show_chart(fig)
    else:
        st.info(
            "Insufficient variation to calculate correlations."
        )

    st.caption(
        "Values near zero indicate weak linear relationships. "
        "Missing values may occur for small or constant groups."
    )

# TAB 3: HR insights
with tab3:

    st.header("HR Insights and Recommendations")

    st.markdown("### Workforce planning")

    st.write(
        f"The current selection contains {total} employee "
        f"records, including {active} active and "
        f"{exited} exited employees."
    )

    st.write(
        "HR can use department-level employee counts to "
        "identify areas that may require workforce planning. "
        "Workload and vacancy information should be reviewed "
        "before making recruitment decisions."
    )

    st.markdown("### Compensation review")

    known = department_summary[
        department_summary["Department"] != "Unknown"
    ]

    if len(known) >= 2:
        highest = known.loc[
            known["Average_Salary"].idxmax()
        ]

        lowest = known.loc[
            known["Average_Salary"].idxmin()
        ]

        difference = (
            highest["Average_Salary"]
            - lowest["Average_Salary"]
        )

        st.write(
            f"{highest['Department']} has the highest "
            f"average monthly salary among the selected "
            f"known departments at "
            f"₹{highest['Average_Salary']:,.2f}. "
            f"The difference from "
            f"{lowest['Department']} is "
            f"₹{difference:,.2f}."
        )

        st.write(
            "HR should investigate whether this difference "
            "is explained by job responsibilities, experience "
            "or seniority before drawing conclusions about "
            "compensation fairness."
        )
    else:
        st.info(
            "Select at least two known departments "
            "for a compensation comparison."
        )

    st.markdown("### Employee performance")

    if not known.empty:
        best = known.loc[
            known["Average_Performance"].idxmax()
        ]

        st.write(
            f"{best['Department']} has the highest average "
            f"performance rating in the selected known "
            f"departments at "
            f"{best['Average_Performance']:.2f}/5 "
            f"across {int(best['Employees'])} records."
        )

    st.write(
        "HR could review training practices, performance "
        "evaluation standards and team responsibilities "
        "to understand departmental differences. "
        "Average ratings alone should not determine "
        "individual employee decisions."
    )

    st.markdown("### Salary and performance relationship")

    r = filtered["Monthly_Salary_INR"].corr(
        filtered["Performance_Rating"]
    )

    if pd.notna(r):
        st.write(
            f"The selected salary-performance Pearson "
            f"correlation coefficient is {r:.3f}."
        )

        if abs(r) < 0.3:
            st.write(
                "This indicates a weak linear association. "
                "Salary alone may not be a useful indicator "
                "of employee performance in this selection."
            )
        else:
            st.write(
                "The observed association requires further "
                "investigation and does not establish causation."
            )

    st.markdown("### Employee retention")

    st.write(
        f"Exited employees account for "
        f"{exited_share:.2f}% of the selected records. "
        "Exit interviews, exit dates and historical workforce "
        "counts would be required to investigate retention "
        "and calculate a meaningful attrition rate."
    )

    st.markdown("### Limitations")

    st.warning(
        "This dashboard uses simulated employee data. "
        "The findings are intended for learning purposes. "
        "Small filtered groups may produce unstable averages "
        "and correlations. Job roles, experience, exit dates "
        "and other important HR variables are unavailable."
    )

# TAB 4: Data explorer
with tab4:

    st.header("Employee Data Explorer")

    st.write(
        "Review and download employee records matching "
        "the selected dashboard filters."
    )

    st.dataframe(
        filtered,
        width="stretch",
        hide_index=True
    )

    st.subheader("Department Summary")

    st.dataframe(
        department_summary.round(2),
        width="stretch",
        hide_index=True
    )

    st.download_button(
        label="Download Filtered Employee Data",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="filtered_hr_data.csv",
        mime="text/csv"
    )

    st.download_button(
        label="Download Department Summary",
        data=department_summary.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="department_summary.csv",
        mime="text/csv"
    )

    st.subheader("Data Quality Summary")

    quality = pd.DataFrame({
        "Check": [
            "Total source records",
            "Selected records",
            "Missing values in selection",
            "Duplicate employee IDs",
            "Unknown department records"
        ],
        "Result": [
            len(df),
            len(filtered),
            int(filtered.isna().sum().sum()),
            int(filtered["Employee_ID"].duplicated().sum()),
            int((filtered["Department"] == "Unknown").sum())
        ]
    })

    st.dataframe(
        quality,
        hide_index=True,
        width="stretch"
    )

# Footer
st.divider()

st.caption(
    "HR Data Analyst Internship | Week 3 | "
    "Data Visualization and Reporting | "
    "Developed using Python, Streamlit and Plotly"
)
