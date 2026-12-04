# Python Practising Projects

A collection of 10 beginner-friendly Python projects built to practise Python programming, problem-solving, file handling, data analysis, GUI development, web scraping, database management, and workflow automation.

## Projects

| No. | Project | Description | Technologies |
|---|---|---|---|
| 1 | Calculator | GUI calculator for basic arithmetic operations | Python, Tkinter |
| 2 | Number Guessing Game | Guess a random number with difficulty levels | Python, Random |
| 3 | To-Do List | Add, view, complete, and delete tasks | Python, JSON |
| 4 | Students Marks Report | Calculate totals, percentages, and grades from student records | Python, CSV |
| 5 | Sales Report from Excel | Analyse sales by product, month, and city; export an Excel report with charts | Python, Pandas, OpenPyXL |
| 6 | File Organizer | Organize files into folders based on file extensions | Python, OS, Pathlib, Shutil |
| 7 | Expense Tracker | Record expenses and view totals, categories, and charts | Python, Pandas, Matplotlib |
| 8 | Web Scraping into Excel | Scrape book names, prices, and ratings from all website pages and save data into Excel | Python, Requests, BeautifulSoup, Pandas, OpenPyXL |
| 9 | Employee Database Management System | Add, search, update, delete, and manage employee records using SQLite; export employee data to Excel and calculate department-wise average salaries | Python, SQLite, Pandas, OpenPyXL |
| 10 | Team Automation | Automate multiple team Excel files, merge sales data, and generate consolidated weekly reports with charts | Python, Pandas, OpenPyXL, Matplotlib |

## Folder Structure

```text
Practising-Projects/
│
├── 01_Calculator/
├── 02_Number-Guessing-Game/
├── 03_To-Do-List/
├── 04_Students-Marks-Report/
├── 05_Sales-Report-from-Excel/
├── 06_File-Organizer/
├── 07_Expense-Tracker/
├── 08_Web-Scraping-Excel/
├── 09_Employee-Database/
├── 10_Team-Automation/
│   ├── input_files/
│   ├── output/
│   ├── generate_sample_data.py
│   ├── team_automation.py
│   ├── requirements.txt
│   └── README.md
│
├── Archive/
├── .gitignore
├── README.md
└── requirements.txt
```

## Requirements

- Python 3.10 or later recommended
- VS Code (recommended)
- Required Python packages listed in project requirements files

## Installation

Clone this repository:

```bash
git clone https://github.com/nikhil-meena5/Practising-Projects.git
cd Practising-Projects
```

Install the root requirements:

```bash
pip install -r requirements.txt
```

For Web Scraping project:

```powershell
pip install -r .\08_Web-Scraping-Excel\requirements.txt
```

For Employee Database project:

```powershell
pip install -r .\09_Employee-Database\requirements.txt
```

For Team Automation project:

```powershell
pip install -r .\10_Team-Automation\requirements.txt
```

## How to Run

Run these commands from the main project folder.

### 1. Calculator

```bash
python .\01_Calculator\calculator_gui.py
```

### 2. Number Guessing Game

```bash
python .\02_Number-Guessing-Game\number_guessing.py
```

### 3. To-Do List

```bash
python .\03_To-Do-List\todo_list.py
```

### 4. Students Marks Report

```bash
python .\04_Students-Marks-Report\students_marks_report.py
```

### 5. Sales Report from Excel

```bash
python .\05_Sales-Report-from-Excel\sales_report.py --input .\05_Sales-Report-from-Excel\sales_data.xlsx
```

To generate the sample Excel dataset:

```powershell
Set-Location .\05_Sales-Report-from-Excel
python .\generate_sample_data.py
Set-Location ..
```

### 6. File Organizer

Place files you want to organize inside the `Test-Input` folder, then run:

```bash
python .\06_File-Organizer\file_organizer.py
```

### 7. Expense Tracker

```bash
python .\07_Expense-Tracker\expense_tracker.py
```

### 8. Web Scraping into Excel

```bash
python .\08_Web-Scraping-Excel\web_scraper.py
```

This project collects book names, prices, and ratings from Books to Scrape and saves the results in `books_data.xlsx`.

### 9. Employee Database Management System

```bash
python .\09_Employee-Database\employee_database.py
```

This project uses SQLite to store and manage employee records. It supports adding employees, searching by name, updating salaries, deleting records, listing all employees, exporting data to Excel, and calculating department-wise average salaries.

### 10. Team Automation

First, navigate to the project folder:

```powershell
Set-Location .\10_Team-Automation
```

Generate sample Excel files:

```powershell
py generate_sample_data.py
```

Run the automation script:

```powershell
py team_automation.py
```

The project processes multiple team Excel files, validates and combines sales records, calculates total sales, and generates a consolidated weekly report.

The generated report is saved at:

`output/Weekly_Team_Report.xlsx`

The Excel report contains:

1. Summary
2. Combined Data
3. Product Report
4. City Report
5. Monthly Report
6. Team Report

Return to the main repository folder:

```powershell
Set-Location ..
```

## Skills Practised

- Python fundamentals and functions
- Conditional statements and loops
- Data structures
- File handling with CSV and JSON
- Exception handling and input validation
- Object-oriented and GUI programming concepts
- Data analysis using Pandas
- Excel file handling using OpenPyXL
- Data visualization using Matplotlib
- Web scraping using Requests and BeautifulSoup
- HTML parsing and pagination
- Database management using SQLite
- SQL operations: CREATE, INSERT, SELECT, UPDATE, DELETE, GROUP BY, AVG()
- Working with folders and files
- Excel automation and report generation
- Data cleaning, validation, and merging
- Git and GitHub basics

## Author

**Nikhil Meena**

GitHub: [nikhil-meena5](https://github.com/nikhil-meena5)

---

This repository is part of my Python learning and practice journey. I will continue improving these projects as I learn new concepts.