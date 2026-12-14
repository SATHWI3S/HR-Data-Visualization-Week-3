from pathlib import Path
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# 1. Project configuration
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "hr_cleaned.csv"
OUTPUT_FILE = BASE_DIR / "hr_dashboard.html"

df = pd.read_csv(DATA_FILE)

df["Join_Date"] = pd.to_datetime(df["Join_Date"])
df["Joining_Year"] = df["Join_Date"].dt.year

# --------------------------------------------------
# 2. Calculate workforce metrics
# --------------------------------------------------

total = len(df)
active = df["Employment_Status"].eq("Active").sum()
exited = df["Employment_Status"].eq("Exited").sum()

avg_salary = df["Monthly_Salary_INR"].mean()
avg_performance = df["Performance_Rating"].mean()
avg_age = df["Age"].mean()

exited_share = exited / total * 100 if total else 0

department_summary = (
    df.groupby("Department")
    .agg(
        Employees=("Employee_ID", "count"),
        Average_Salary=("Monthly_Salary_INR", "mean"),
        Average_Performance=("Performance_Rating", "mean")
    )
    .reset_index()
)

department_counts = (
    df["Department"]
    .value_counts()
    .rename_axis("Department")
    .reset_index(name="Employees")
)

status_counts = (
    df["Employment_Status"]
    .value_counts()
    .rename_axis("Status")
    .reset_index(name="Employees")
)

joining_counts = (
    df["Joining_Year"]
    .value_counts()
    .sort_index()
    .rename_axis("Year")
    .reset_index(name="Employees")
)

correlation = df[
    ["Age", "Monthly_Salary_INR", "Performance_Rating"]
].corr()

salary_performance_corr = correlation.loc[
    "Monthly_Salary_INR", "Performance_Rating"
]

# --------------------------------------------------
# 3. Create interactive charts
# --------------------------------------------------

fig1 = px.bar(
    department_counts,
    x="Department",
    y="Employees",
    text="Employees",
    title="Employee Distribution by Department",
    color_discrete_sequence=["#1769aa"]
)

fig2 = px.pie(
    status_counts,
    names="Status",
    values="Employees",
    hole=0.55,
    title="Employment Status Distribution",
    color="Status",
    color_discrete_map={
        "Active": "#1769aa",
        "Exited": "#e8a354"
    }
)

fig2.update_traces(textinfo="label+percent")

fig3 = px.histogram(
    df,
    x="Age",
    nbins=8,
    title="Employee Age Distribution",
    color_discrete_sequence=["#218c86"],
    labels={"Age": "Age (Years)"}
)

fig3.update_layout(bargap=0.03)

fig4 = px.bar(
    joining_counts,
    x="Year",
    y="Employees",
    text="Employees",
    title="Employee Records by Joining Year",
    color_discrete_sequence=["#8577bd"]
)

fig4.update_xaxes(type="category")

fig5 = px.bar(
    department_summary.sort_values("Average_Salary"),
    x="Average_Salary",
    y="Department",
    orientation="h",
    title="Average Monthly Salary by Department",
    color_discrete_sequence=["#218c86"],
    labels={"Average_Salary": "Average Salary (INR)"}
)

fig6 = px.bar(
    department_summary.sort_values("Average_Performance"),
    x="Average_Performance",
    y="Department",
    orientation="h",
    title="Average Performance by Department",
    color_discrete_sequence=["#8577bd"],
    labels={"Average_Performance": "Average Rating"}
)

fig6.update_xaxes(range=[0, 5])

fig7 = px.box(
    df,
    x="Department",
    y="Monthly_Salary_INR",
    title="Salary Distribution by Department",
    color_discrete_sequence=["#1769aa"],
    labels={"Monthly_Salary_INR": "Monthly Salary (INR)"}
)

fig8 = px.scatter(
    df,
    x="Monthly_Salary_INR",
    y="Performance_Rating",
    color="Department",
    opacity=0.75,
    title="Salary vs Performance Rating",
    labels={
        "Monthly_Salary_INR": "Monthly Salary (INR)",
        "Performance_Rating": "Performance Rating"
    }
)

fig9 = px.imshow(
    correlation,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    aspect="auto",
    title="Correlation Between HR Metrics"
)

figures = [
    fig1, fig2, fig3, fig4, fig5,
    fig6, fig7, fig8, fig9
]

for fig in figures:
    fig.update_layout(
        template="plotly_white",
        height=430,
        font=dict(
            family="Arial",
            size=13,
            color="#24364b"
        ),
        title_font_size=17,
        margin=dict(l=55, r=35, t=65, b=55),
        paper_bgcolor="white",
        plot_bgcolor="white"
    )

# --------------------------------------------------
# 4. Convert charts to standalone HTML
# --------------------------------------------------

chart_html = []

for index, fig in enumerate(figures):
    chart_html.append(
        fig.to_html(
            full_html=False,
            include_plotlyjs=True if index == 0 else False,
            config={
                "responsive": True,
                "displaylogo": False
            }
        )
    )

# --------------------------------------------------
# 5. Prepare HR insights
# --------------------------------------------------

known_departments = department_summary[
    department_summary["Department"] != "Unknown"
]

largest_department = department_counts.iloc[0]

highest_salary = known_departments.loc[
    known_departments["Average_Salary"].idxmax()
]

lowest_salary = known_departments.loc[
    known_departments["Average_Salary"].idxmin()
]

salary_gap = (
    highest_salary["Average_Salary"]
    - lowest_salary["Average_Salary"]
)

highest_performance = known_departments.loc[
    known_departments["Average_Performance"].idxmax()
]

missing_values = int(df.isna().sum().sum())
duplicate_ids = int(df["Employee_ID"].duplicated().sum())
unknown_departments = int(df["Department"].eq("Unknown").sum())

summary_table = department_summary.round(2).to_html(
    index=False,
    classes="data-table",
    border=0
)

quality_df = pd.DataFrame({
    "Quality Check": [
        "Total employee records",
        "Missing values",
        "Duplicate employee IDs",
        "Unknown department records"
    ],
    "Result": [
        total,
        missing_values,
        duplicate_ids,
        unknown_departments
    ]
})

quality_table = quality_df.to_html(
    index=False,
    classes="data-table",
    border=0
)

# --------------------------------------------------
# 6. Build the HTML dashboard
# --------------------------------------------------

html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>HR Workforce Analytics Dashboard</title>

<style>
* {{
    box-sizing: border-box;
}}

body {{
    margin: 0;
    background: #f1f5f9;
    font-family: Arial, sans-serif;
    color: #172b4d;
    line-height: 1.6;
}}

header {{
    background: #142d4e;
    color: white;
    padding: 38px 5%;
}}

header h1 {{
    margin: 0;
    font-size: 34px;
}}

header p {{
    margin: 8px 0 0;
    color: #dbeafe;
}}

nav {{
    background: white;
    padding: 16px 5%;
    border-bottom: 1px solid #dbe2ea;
}}

nav a {{
    color: #1769aa;
    text-decoration: none;
    font-weight: bold;
    display: inline-block;
    margin: 5px 24px 5px 0;
}}

nav a:hover {{
    text-decoration: underline;
}}

main {{
    max-width: 1600px;
    margin: auto;
    padding: 30px 4%;
}}

.kpi-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
}}

.kpi {{
    background: white;
    padding: 24px;
    border-radius: 12px;
    border-left: 5px solid #1769aa;
    box-shadow: 0 3px 12px #0000000a;
}}

.kpi-label {{
    color: #526478;
    font-size: 15px;
}}

.kpi-value {{
    font-size: 32px;
    font-weight: bold;
    color: #1769aa;
    margin-top: 8px;
}}

.chart-grid {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 20px;
}}

.chart {{
    background: white;
    padding: 15px;
    border-radius: 12px;
    overflow: hidden;
    min-width: 0;
    box-shadow: 0 3px 12px #0000000a;
}}

.full-width {{
    grid-column: 1 / -1;
}}

.section {{
    margin-top: 42px;
}}

.section h2 {{
    border-bottom: 2px solid #dbe2ea;
    padding-bottom: 10px;
}}

.note {{
    color: #64748b;
    font-size: 14px;
    padding: 0 10px;
}}

.insight {{
    background: white;
    padding: 20px 24px;
    margin-bottom: 16px;
    border-radius: 10px;
    border-left: 4px solid #218c86;
}}

.insight h3 {{
    margin-top: 0;
}}

.warning {{
    background: #fff8df;
    border-left: 4px solid #e8a354;
    padding: 20px;
    border-radius: 8px;
}}

.table-container {{
    background: white;
    padding: 20px;
    border-radius: 10px;
    overflow-x: auto;
}}

.data-table {{
    width: 100%;
    border-collapse: collapse;
}}

.data-table th {{
    background: #142d4e;
    color: white;
    text-align: left;
}}

.data-table th,
.data-table td {{
    padding: 12px;
    border-bottom: 1px solid #e2e8f0;
}}

.data-table tr:nth-child(even) {{
    background: #f8fafc;
}}

footer {{
    background: #142d4e;
    color: white;
    text-align: center;
    padding: 25px;
    margin-top: 35px;
}}

@media (max-width: 800px) {{
    .kpi-grid {{
        grid-template-columns: repeat(2, 1fr);
    }}

    .chart-grid {{
        grid-template-columns: 1fr;
    }}

    header h1 {{
        font-size: 25px;
    }}
}}

@media (max-width: 480px) {{
    .kpi-grid {{
        grid-template-columns: 1fr;
    }}
}}
</style>
</head>

<body>

<header>
    <h1>HR Workforce Analytics Dashboard</h1>
    <p>Week 3 | Data Visualization and Reporting</p>
    <p>Standalone analytical report | Sathwik Kadiyam</p>
</header>

<nav>
    <a href="#overview">Overview</a>
    <a href="#workforce">Workforce</a>
    <a href="#compensation">Compensation</a>
    <a href="#insights">HR Insights</a>
    <a href="#summary">Data Summary</a>
</nav>

<main>

<section id="overview">
    <h2>Executive Overview</h2>

    <div class="kpi-grid">

        <div class="kpi">
            <div class="kpi-label">Employee Records</div>
            <div class="kpi-value">{total}</div>
        </div>

        <div class="kpi">
            <div class="kpi-label">Active Employees</div>
            <div class="kpi-value">{active}</div>
        </div>

        <div class="kpi">
            <div class="kpi-label">Exited Employees</div>
            <div class="kpi-value">{exited}</div>
        </div>

        <div class="kpi">
            <div class="kpi-label">Average Monthly Salary</div>
            <div class="kpi-value">&#8377;{avg_salary:,.0f}</div>
        </div>

        <div class="kpi">
            <div class="kpi-label">Average Performance</div>
            <div class="kpi-value">{avg_performance:.2f}/5</div>
        </div>

        <div class="kpi">
            <div class="kpi-label">Average Age</div>
            <div class="kpi-value">{avg_age:.2f} years</div>
        </div>

    </div>

    <p class="note">
        Exited employee share: {exited_share:.2f}%.
        This is not an annual attrition rate.
    </p>

    <p class="note">
        This standalone dashboard displays the complete dataset.
        Hover over charts for details, zoom where supported,
        and use chart controls to download visualizations.
        Dataset-level filtering is available in the Streamlit version.
    </p>
</section>

<section id="workforce" class="section">

    <h2>Workforce Overview</h2>

    <div class="chart-grid">

        <div class="chart">
            {chart_html[0]}
            <p class="note">
                Compare workforce size across departments.
            </p>
        </div>

        <div class="chart">
            {chart_html[1]}
            <p class="note">
                Shows active and exited employee proportions.
            </p>
        </div>

        <div class="chart">
            {chart_html[2]}
            <p class="note">
                Reveals the distribution of employee ages.
            </p>
        </div>

        <div class="chart">
            {chart_html[3]}
            <p class="note">
                Joining-year distribution of available records,
                not a complete historical hiring trend.
            </p>
        </div>

    </div>

</section>

<section id="compensation" class="section">

    <h2>Compensation and Performance</h2>

    <div class="chart-grid">

        <div class="chart">
            {chart_html[4]}
            <p class="note">
                Compare compensation while considering role,
                experience and department size.
            </p>
        </div>

        <div class="chart">
            {chart_html[5]}
            <p class="note">
                Performance ratings range from 1 to 5.
            </p>
        </div>

        <div class="chart">
            {chart_html[6]}
            <p class="note">
                Box plots reveal salary medians and variability.
            </p>
        </div>

        <div class="chart">
            {chart_html[7]}
            <p class="note">
                Association does not establish causation.
            </p>
        </div>

        <div class="chart full-width">
            {chart_html[8]}
            <p class="note">
                Correlation values near zero indicate weak
                linear relationships.
            </p>
        </div>

    </div>

</section>

<section id="insights" class="section">

    <h2>HR Insights and Recommendations</h2>

    <div class="insight">
        <h3>Workforce Planning</h3>
        <p>
            {largest_department["Department"]} has the largest
            employee group with {largest_department["Employees"]}
            records. Review workloads and vacancies before
            making recruitment decisions.
        </p>
    </div>

    <div class="insight">
        <h3>Compensation Review</h3>
        <p>
            {highest_salary["Department"]} has the highest
            average salary among known departments at
            &#8377;{highest_salary["Average_Salary"]:,.2f}.
            The difference from
            {lowest_salary["Department"]} is
            &#8377;{salary_gap:,.2f}.
            Investigate job roles, experience and seniority
            before drawing conclusions about salary fairness.
        </p>
    </div>

    <div class="insight">
        <h3>Employee Performance</h3>
        <p>
            {highest_performance["Department"]} has the highest
            average performance among known departments at
            {highest_performance["Average_Performance"]:.2f}/5
            across {highest_performance["Employees"]} records.
            Review training practices and evaluation standards.
            Department averages should not determine
            individual employee decisions.
        </p>
    </div>

    <div class="insight">
        <h3>Salary and Performance Relationship</h3>
        <p>
            The Pearson correlation coefficient is
            {salary_performance_corr:.3f}, indicating a very
            weak linear relationship in this dataset.
            Salary alone should not be used to predict
            employee performance.
        </p>
    </div>

    <div class="insight">
        <h3>Employee Retention</h3>
        <p>
            {exited} employee records are classified as exited,
            representing {exited_share:.2f}% of the dataset.
            Exit interviews, exit dates and historical workforce
            counts are required for meaningful attrition analysis.
        </p>
    </div>

    <div class="warning">
        <strong>Dataset Limitations</strong>
        <p>
            This project uses simulated HR data for educational
            purposes. Job roles, experience, seniority and exit
            dates are unavailable. Small department groups may
            produce unstable statistics. The findings should
            not be treated as evidence about a real organization.
        </p>
    </div>

</section>

<section id="summary" class="section">

    <h2>Department Summary</h2>

    <div class="table-container">
        {summary_table}
    </div>

    <h2>Data Quality Summary</h2>

    <div class="table-container">
        {quality_table}
    </div>

</section>

</main>

<footer>
    HR Data Analyst Internship | Week 3 |
    Data Visualization and Reporting
    <br>
    Developed by Sathwik Kadiyam using Python and Plotly
</footer>

</body>
</html>
"""

# --------------------------------------------------
# 7. Save the standalone dashboard
# --------------------------------------------------

OUTPUT_FILE.write_text(html, encoding="utf-8")

print("=" * 55)
print("HTML DASHBOARD GENERATED SUCCESSFULLY")
print("=" * 55)
print(f"Employee records: {total}")
print(f"Interactive charts: {len(figures)}")
print(f"Output file: {OUTPUT_FILE}")
print(f"File size: {OUTPUT_FILE.stat().st_size / 1024 / 1024:.2f} MB")
print("Open hr_dashboard.html in any modern web browser.")
print("=" * 55)
