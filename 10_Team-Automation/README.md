# 10. Team Automation – Weekly Sales Reporting

A Python-based automation project that combines multiple team Excel files into one consolidated weekly sales report.

## Features

- Reads multiple Excel files automatically.
- Validates required columns and cleans data.
- Calculates total sales.
- Combines all team records into one dataset.
- Generates product-wise, city-wise, monthly, and team-wise reports.
- Creates an Excel dashboard with a sales chart.
- Measures execution time.

## Project Structure

```text
10_Team-Automation/
│
├── input_files/
│   ├── sales_team_1.xlsx
│   ├── sales_team_2.xlsx
│   ├── sales_team_3.xlsx
│   ├── sales_team_4.xlsx
│   └── sales_team_5.xlsx
│
├── output/
│   └── Weekly_Team_Report.xlsx
│
├── generate_sample_data.py
├── team_automation.py
├── requirements.txt
└── README.md
```

## Technologies Used

- Python
- Pandas
- OpenPyXL
- Matplotlib
- Excel

## Installation

Install the required libraries:

```bash
py -m pip install -r requirements.txt
```

## How to Run

**Step 1:** Generate sample Excel files.

```bash
py generate_sample_data.py
```

**Step 2:** Run the automation script.

```bash
py team_automation.py
```

**Step 3:** Open the generated report.

```text
output/Weekly_Team_Report.xlsx
```

## Excel Report Sheets

1. Summary
2. Combined Data
3. Product Report
4. City Report
5. Monthly Report
6. Team Report

## Sample Execution Results

| Metric | Result |
|---|---:|
| Excel Files Processed | 5 |
| Total Records | 500 |
| Total Sales | ₹2,67,41,400 |
| Execution Time | 0.56 seconds |

*Results are from the current randomly generated sample dataset.*

## Learning Outcomes

- Excel file automation
- Data cleaning and validation
- Data merging using Pandas
- GroupBy and aggregation
- Excel report generation
- Data visualization
- Python workflow automation

## Author

Python Practising Projects – Project 10