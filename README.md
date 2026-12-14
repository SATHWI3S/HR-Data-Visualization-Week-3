
# HR Workforce Analytics Dashboard - Week 3

## Project Overview

This project was developed as part of Week 3 of the HR Data Analyst Internship, focusing on Data Visualization and Reporting.

The project transforms the cleaned HR dataset from Week 1 and statistical findings from Week 2 into an interactive workforce analytics and reporting solution using Python, Streamlit and Plotly.

The project provides two dashboard versions:

- **Interactive Streamlit Dashboard:** Supports dynamic filtering, workforce exploration, HR insights and CSV exports.
- **Standalone HTML Dashboard:** Provides browser-based access to nine interactive visualizations, executive metrics, HR recommendations and summary tables without requiring a running Python server.

The primary purpose is to communicate statistical findings to both technical and non-technical stakeholders and support evidence-based HR decision-making.

## Objectives

- Transform statistical findings into meaningful visualizations.
- Present key HR metrics in a user-friendly dashboard.
- Enable interactive workforce data exploration.
- Identify workforce patterns and departmental differences.
- Analyze compensation and employee performance.
- Communicate statistical relationships clearly.
- Provide actionable recommendations for HR decision-making.
- Ensure reproducibility through documented installation and validation procedures.
- Provide a portable HTML reporting solution.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.13 | Programming and data processing |
| Streamlit | Interactive dashboard development |
| Plotly | Interactive data visualization |
| Pandas | Data manipulation and aggregation |
| NumPy | Numerical operations |
| SciPy | Statistical analysis |
| OpenPyXL | Excel file support |
| HTML and CSS | Standalone dashboard presentation |
| Visual Studio Code | Development environment |
| Git and GitHub | Version control and project documentation |

## Project Continuity

This project builds upon the previous internship assignments.

| Week | Assignment | Outcome |
|---|---|---|
| Week 1 | Data Collection and Preparation | Cleaned HR dataset |
| Week 2 | Statistical Analysis and Trend Identification | Statistical findings and departmental analysis |
| Week 3 | Data Visualization and Reporting | Interactive dashboards and HR recommendations |

Previous projects:

- [Week 1 - Data Collection and Preparation](https://github.com/SATHWI3S/HR-Data-Collection-and-Preparation)
- [Week 2 - Statistical Analysis](https://github.com/SATHWI3S/HR-Statistical-Analysis-Week-2)

## Dataset Description

The dashboard uses a simulated HR dataset containing 99 cleaned employee records.

| Attribute | Description |
|---|---|
| Employee_ID | Unique employee identifier |
| Department | Employee department |
| Age | Employee age in years |
| Monthly_Salary_INR | Monthly salary in Indian Rupees |
| Performance_Rating | Performance rating on a scale of 1 to 5 |
| Join_Date | Employee joining date |
| Employment_Status | Active or Exited |

### Data Quality Summary

| Quality Check | Result |
|---|---:|
| Total employee records | 99 |
| Missing values | 0 |
| Duplicate employee IDs | 0 |
| Unknown department records | 1 |
| Department categories | 6 |

The unknown department record is retained to preserve dataset completeness but is excluded from comparisons identifying the highest-performing or highest-paid known department.

## Project Workflow

1. Import the cleaned HR dataset.
2. Validate data quality.
3. Calculate workforce KPIs.
4. Aggregate departmental statistics.
5. Generate interactive visualizations.
6. Implement dynamic dashboard filters.
7. Interpret statistical findings.
8. Develop HR recommendations.
9. Enable CSV data exports.
10. Generate the standalone HTML dashboard.
11. Validate dashboard outputs.
12. Document results and screenshot evidence.

## Dashboard Versions

### 1. Interactive Streamlit Dashboard

The Streamlit dashboard provides four analytical sections:

- Workforce Overview
- Salary and Performance
- HR Insights
- Data Explorer

Users can dynamically filter the dataset by:

- Department
- Employment status
- Employee age range
- Monthly salary range

The dashboard also provides a reset option to restore the complete dataset.

### 2. Standalone HTML Dashboard

The standalone HTML dashboard is generated using:

`generate_html_dashboard.py`

The generated output is:

`hr_dashboard.html`

Features include:

- Executive overview with six KPI cards.
- Nine interactive Plotly visualizations.
- Section-based navigation.
- Interactive chart tooltips.
- Chart zooming where supported.
- Chart image download controls.
- HR insights and recommendations.
- Department summary table.
- Data quality summary.
- Responsive browser-based presentation.

The HTML dashboard presents the complete dataset. Dataset-level filtering is available in the Streamlit version.

## Key Performance Indicators

| Metric | Result |
|---|---:|
| Total employee records | 99 |
| Active employees | 86 |
| Exited employees | 13 |
| Active employee share | 86.87% |
| Exited employee share | 13.13% |
| Average monthly salary | INR 60,111.11 |
| Average performance rating | 2.93/5 |
| Average employee age | 39.84 years |
| Salary-performance correlation | 0.079 |

The exited employee share represents the proportion of exited records in the available dataset and should not be interpreted as an annual attrition rate.

## Dashboard Visualizations

| Visualization | Chart Type | Analytical Purpose |
|---|---|---|
| Employee distribution by department | Bar chart | Compare departmental workforce size |
| Employment status distribution | Donut chart | Communicate active and exited proportions |
| Employee age distribution | Histogram | Identify workforce age patterns |
| Employee records by joining year | Bar chart | Examine joining-year distribution |
| Average salary by department | Horizontal bar chart | Compare departmental compensation |
| Average performance by department | Horizontal bar chart | Compare departmental performance |
| Salary distribution by department | Box plot | Examine salary medians and variability |
| Salary versus performance | Scatter plot | Explore relationships between variables |
| Correlation between HR metrics | Heatmap | Summarize numerical relationships |

## Visualization Design Rationale

### KPI Cards

KPI cards are positioned at the beginning of the dashboard to provide management with an immediate overview of workforce size, employment status, compensation, performance and age.

### Bar Charts

Bar charts allow straightforward comparisons between departments and joining years. A common numerical baseline makes differences easier to interpret.

### Donut Chart

The donut chart communicates the proportions of active and exited employee records using distinct colors, percentage labels and a legend.

### Histogram

The histogram groups employee ages into intervals, helping stakeholders identify workforce concentration and demographic patterns.

### Horizontal Bar Charts

Horizontal bar charts improve the readability of department names and support comparisons of salary and performance averages.

### Box Plots

Box plots communicate salary medians, quartiles and variability that cannot be adequately represented by averages alone.

### Scatter Plot

The scatter plot displays individual salary and performance observations to help identify potential relationships, clusters and variation.

### Correlation Heatmap

The heatmap uses a diverging color scale and numerical annotations to communicate the strength and direction of linear relationships.

### Accessibility and Readability

The dashboard incorporates:

- Descriptive chart titles.
- Clearly labeled axes.
- Appropriate measurement units.
- Numerical annotations.
- Legends where applicable.
- Consistent visual styling.
- Explanatory captions.
- Logical section organization.
- Interactive tooltips.
- Plain-language interpretations.

## Department-Wise Statistical Summary

| Department | Employees | Average Salary (INR) | Average Performance |
|---|---:|---:|---:|
| Finance | 22 | 62,136.36 | 3.14 |
| HR | 16 | 53,875.00 | 3.19 |
| IT | 16 | 61,312.50 | 2.69 |
| Operations | 19 | 61,842.11 | 3.00 |
| Sales | 25 | 58,760.00 | 2.68 |
| Unknown | 1 | 97,000.00 | 3.00 |

## Descriptive Statistical Findings

| Metric | Mean | Median | Standard Deviation | Minimum | Maximum |
|---|---:|---:|---:|---:|---:|
| Age | 39.84 | 40 | 10.34 | 22 | 59 |
| Monthly salary (INR) | 60,111.11 | 60,000 | 19,979.01 | 26,000 | 99,000 |
| Performance rating | 2.93 | 3 | 1.53 | 1 | 5 |

## Correlation Analysis

| Variable Pair | Pearson Correlation | Interpretation |
|---|---:|---|
| Age and salary | 0.004 | Negligible linear relationship |
| Age and performance | -0.048 | Very weak negative relationship |
| Salary and performance | 0.079 | Very weak positive relationship |

### Statistical Significance

The Week 2 Pearson correlation test between salary and performance produced:

- Correlation coefficient: approximately 0.079
- P-value: approximately 0.438
- Significance level: 0.05

Since the p-value exceeds the significance level, the null hypothesis is not rejected.

The dataset provides insufficient evidence of a statistically significant linear relationship between salary and performance.

This does not prove that compensation has no effect on employee performance.

## Business Insights and Recommendations

### 1. Workforce Planning

Sales contains 25 employee records, representing approximately 25.25% of the dataset.

Recommended actions:

- Review departmental workload and staffing requirements.
- Compare current vacancies with business demand.
- Evaluate productivity before expanding workforce size.
- Develop department-specific workforce planning strategies.

Expected business benefit:

Improved workforce allocation and more informed recruitment decisions.

### 2. Compensation Management

Finance has the highest average monthly salary among known departments at INR 62,136.36, while HR has an average salary of INR 53,875.00.

The difference is INR 8,261.36 per month.

Recommended actions:

- Conduct role-based compensation benchmarking.
- Review employee experience and seniority.
- Compare compensation for equivalent responsibilities.
- Investigate salary differences before drawing conclusions about fairness.

Expected business benefit:

More informed compensation reviews and improved salary transparency.

### 3. Performance Management

HR has the highest average performance rating among known departments at 3.19/5, while Sales and IT have average ratings of 2.68/5 and 2.69/5 respectively.

Recommended actions:

- Review training practices across departments.
- Evaluate performance assessment consistency.
- Identify department-specific skill development requirements.
- Monitor performance improvement after training interventions.

Department averages should not be used as the sole basis for individual employee decisions.

Expected business benefit:

Better-targeted employee development and more consistent performance evaluation.

### 4. Employee Retention

The dataset contains 13 exited employee records.

| Department | Exited Records |
|---|---:|
| Finance | 5 |
| Operations | 4 |
| Sales | 3 |
| IT | 1 |
| HR | 0 |
| Unknown | 0 |

Finance and Operations account for 9 of the 13 exited records.

Recommended actions:

- Investigate exit reasons through structured exit interviews.
- Collect historical workforce counts and exit dates.
- Monitor employee engagement.
- Evaluate department-specific retention concerns.
- Establish time-based attrition monitoring.

The exited employee share of 13.13% is not an annual attrition rate.

Expected business benefit:

Improved understanding of employee turnover and better-informed retention strategies.

### 5. Salary and Performance Relationship

The Pearson correlation coefficient of approximately 0.079 indicates a very weak positive linear relationship.

Recommended actions:

- Avoid using salary alone to predict employee performance.
- Investigate additional variables such as training, experience and job responsibilities.
- Evaluate employee performance using multiple relevant indicators.
- Conduct further analysis using larger and more representative datasets.

Expected business benefit:

More balanced and evidence-based performance management decisions.

## HR Action Plan

The following proposed action plan demonstrates how dashboard findings could be translated into measurable HR initiatives.

| Priority | Recommended Action | Suggested Owner | Proposed Timeline | Monitoring Metric |
|---|---|---|---|---|
| High | Investigate employee exit reasons | HR Management | 30 days | Exit interview completion |
| High | Review departmental salary differences | Compensation Team | 60 days | Comparable-role salary differences |
| Medium | Assess training requirements | Learning and Development | 60 days | Training participation and performance changes |
| Medium | Review workforce allocation | Department Managers | 30 days | Workload and vacancy indicators |
| Medium | Resolve unknown department record | HR Data Team | 7 days | Unclassified records |
| Ongoing | Monitor workforce indicators | HR Analytics Team | Monthly | Workforce KPI trends |

These actions and timelines are proposed recommendations rather than activities completed by a real organization.

## Data Explorer and Export Functionality

The Streamlit Data Explorer allows users to:

- View employee-level records.
- Explore department-wise summaries.
- Apply workforce filters.
- Download filtered employee data.
- Download departmental summary statistics.
- Review data quality indicators.

Sample exported files are available in the `exports` directory:

- `filtered_hr_data.csv`
- `department_summary.csv`

The full-dataset exports were verified to contain:

- 99 employee records.
- 6 department categories.

## Project Structure

    HR-Data-Visualization-Week-3/
    |
    |-- hr_dashboard.py
    |-- generate_html_dashboard.py
    |-- hr_dashboard.html
    |-- hr_cleaned.csv
    |-- hr_statistical_analysis.xlsx
    |-- requirements.txt
    |-- README.md
    |-- .gitignore
    |
    |-- exports/
    |   |-- filtered_hr_data.csv
    |   |-- department_summary.csv
    |
    |-- screenshots/
        |-- 01_dashboard_overview.png
        |-- ...
        |-- 15_export_verification.png
        |-- 16_html_dashboard_overview.png
        |-- ...
        |-- 25_html_data_quality.png

## Installation and Reproducibility

### Prerequisites

- Python 3.13
- Git
- Modern web browser
- Internet connection for initial dependency installation

### Step 1: Clone the repository

```bash
git clone https://github.com/SATHWI3S/HR-Data-Visualization-Week-3.git
```

### Step 2: Navigate to the project directory

```bash
cd HR-Data-Visualization-Week-3
```

### Step 3: Verify Python installation

```bash
python --version
```

### Step 4: Create a virtual environment

```bash
python -m venv .venv
```

### Step 5: Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 6: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 7: Launch the Streamlit dashboard

```bash
python -m streamlit run hr_dashboard.py
```

### Step 8: Open the dashboard

Navigate to:

http://localhost:8501

The dashboard may open automatically in the default browser.

To stop the Streamlit server, press `Ctrl + C` in the terminal.

## Standalone HTML Dashboard Execution

### Option 1: Open the existing HTML dashboard

Open `hr_dashboard.html` directly using a modern web browser.

No running Streamlit server is required.

### Option 2: Regenerate the HTML dashboard

From the project directory, execute:

```bash
python generate_html_dashboard.py
```

Expected output:

    HTML DASHBOARD GENERATED SUCCESSFULLY
    Employee records: 99
    Interactive charts: 9
    Output file: hr_dashboard.html

Open the generated HTML file in a browser.

On Windows PowerShell:

```powershell
start hr_dashboard.html
```

## Dashboard Validation

| Test | Expected Result |
|---|---|
| Default Streamlit dashboard | 99 employee records |
| Sales department filter | 25 employee records |
| Sales active records | 22 |
| Sales exited records | 3 |
| Exited status filter | 13 employee records |
| Reset all filters | Restore 99 records |
| Full employee data export | 99 records |
| Department summary export | 6 department categories |
| Missing value check | 0 |
| Duplicate employee ID check | 0 |
| Unknown department check | 1 |
| HTML dashboard generation | Successful |
| HTML dashboard visualizations | 9 charts |
| HTML executive overview | Matches Streamlit default KPIs |

### Export Verification

Execute the following command from the project directory:

```bash
python -c "import pandas as pd; print('Employee records:', len(pd.read_csv('exports/filtered_hr_data.csv'))); print('Department records:', len(pd.read_csv('exports/department_summary.csv')))"
```

Expected output:

    Employee records: 99
    Department records: 6

## Dashboard Screenshots

The project includes 25 screenshots documenting dashboard functionality, analytical findings, filter testing, export verification and standalone HTML reporting.

### Interactive Streamlit Dashboard

![Streamlit Dashboard Overview](screenshots/01_dashboard_overview.png)

### Workforce Distribution

![Workforce Distribution](screenshots/02_workforce_distribution.png)

### Interactive Filter Testing

![Sales Filter Test](screenshots/04_sales_filter_test.png)

### Correlation Analysis

![Correlation Heatmap](screenshots/09_correlation_heatmap.png)

### HR Insights

![HR Insights](screenshots/10_hr_insights.png)

### Standalone HTML Dashboard

![HTML Dashboard Overview](screenshots/16_html_dashboard_overview.png)

### HTML Workforce Distribution

![HTML Workforce Distribution](screenshots/17_html_workforce_distribution.png)

### HTML Compensation and Performance

![HTML Compensation and Performance](screenshots/19_html_salary_performance.png)

### HTML Salary Distribution and Scatter Plot

![HTML Salary Distribution](screenshots/20_html_salary_distribution_scatter.png)

### HTML Correlation Heatmap

![HTML Correlation Heatmap](screenshots/21_html_correlation_heatmap.png)

### HTML HR Recommendations

![HTML HR Insights](screenshots/22_html_hr_insights.png)

### HTML Data Quality Summary

![HTML Data Quality](screenshots/25_html_data_quality.png)

Additional screenshots are available in the [screenshots directory](screenshots/).

## Deliverables

| Deliverable | File or Directory |
|---|---|
| Interactive dashboard | hr_dashboard.py |
| Standalone dashboard generator | generate_html_dashboard.py |
| Standalone HTML dashboard | hr_dashboard.html |
| Cleaned HR dataset | hr_cleaned.csv |
| Statistical analysis workbook | hr_statistical_analysis.xlsx |
| Employee data export | exports/filtered_hr_data.csv |
| Department summary export | exports/department_summary.csv |
| Screenshot evidence | screenshots/ |
| Dependency documentation | requirements.txt |
| Project documentation | README.md |

## Limitations

- The dataset contains simulated employee records.
- The sample size is limited to 99 records.
- One employee record has an unknown department.
- Job roles, experience and seniority are unavailable.
- Exit dates and exit reasons are unavailable.
- Correlation does not establish causation.
- Small department groups may produce unstable statistics.
- Joining-year distributions do not represent complete historical hiring trends.
- Exited employee share is not an annual attrition rate.
- The standalone HTML dashboard does not support dataset-level filtering.
- Findings should not be treated as evidence about a real organization.

## Ethical Considerations

- The project uses simulated data for educational purposes.
- Employee-level information should be protected when working with real HR datasets.
- Department averages should not determine individual employee decisions.
- Compensation comparisons should account for relevant job characteristics.
- Demographic information should not be used to support discriminatory employment decisions.
- Statistical findings should be interpreted alongside organizational context.

## Future Enhancements

- Integration with authorized real-world HR datasets.
- Historical attrition analysis.
- Employee tenure analysis.
- Recruitment and retention monitoring.
- Role-based dashboard access.
- Cloud deployment.
- Automated report generation.
- Additional accessibility improvements.
- Integration with HR information systems.
- Periodic workforce KPI monitoring.

## Conclusion

The HR Workforce Analytics Dashboard demonstrates how statistical findings can be transformed into meaningful visualizations, interactive reporting and practical HR recommendations.

The Streamlit dashboard supports dynamic workforce exploration, while the standalone HTML dashboard provides a portable reporting solution for stakeholders.

By combining statistical analysis, visualization design, data quality validation, export functionality and documented reproducibility, the project establishes a comprehensive foundation for evidence-based HR decision support.

## Author

**Sathwik Kadiyam**

HR Data Analyst Internship

Week 3 - Data Visualization and Reporting
