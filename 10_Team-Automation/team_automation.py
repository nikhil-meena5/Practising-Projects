
import pandas as pd
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, Reference
import time

# =====================================
# 1. START AUTOMATION
# =====================================

start_time = time.time()

BASE_DIR = Path(__file__).resolve().parent

INPUT_FOLDER = BASE_DIR / "input_files"
OUTPUT_FOLDER = BASE_DIR / "output"

OUTPUT_FOLDER.mkdir(exist_ok=True)

OUTPUT_FILE = OUTPUT_FOLDER / "Weekly_Team_Report.xlsx"

print("\nWEEKLY TEAM AUTOMATION STARTED")
print("=" * 45)


# =====================================
# 2. READ EXCEL FILES
# =====================================

required_columns = [
    "Date",
    "Product",
    "Quantity",
    "Price",
    "City"
]

excel_files = list(INPUT_FOLDER.glob("*.xlsx"))

if not excel_files:
    raise FileNotFoundError("No Excel files found!")

all_data = []

for file in excel_files:

    print(f"Reading file: {file.name}")

    df = pd.read_excel(file)

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"{file.name} is missing: {missing_columns}"
        )

    df = df[required_columns].copy()

    # =================================
    # 3. DATA CLEANING
    # =================================

    df["Date"] = pd.to_datetime(
        df["Date"], errors="coerce"
    )

    df["Quantity"] = pd.to_numeric(
        df["Quantity"], errors="coerce"
    )

    df["Price"] = pd.to_numeric(
        df["Price"], errors="coerce"
    )

    df["City"] = df["City"].astype("string").str.strip()

    df["Product"] = df["Product"].astype("string").str.strip()

    df = df.dropna(subset=required_columns)

    df = df[
        (df["Quantity"] > 0) &
        (df["Price"] > 0) &
        (df["Product"] != "") &
        (df["City"] != "")
    ]

    # =================================
    # 4. CALCULATE TOTAL SALES
    # =================================

    df["Total Sales"] = (
        df["Quantity"] * df["Price"]
    )

    df["Team"] = file.stem

    all_data.append(df)


# =====================================
# 5. MERGE ALL FILES
# =====================================

combined = pd.concat(
    all_data,
    ignore_index=True
)

if combined.empty:
    raise ValueError("No valid sales records found!")

print("\nAll files merged successfully!")


# =====================================
# 6. SALES ANALYSIS
# =====================================

total_sales = combined["Total Sales"].sum()

total_orders = len(combined)

total_quantity = combined["Quantity"].sum()

average_sales = combined["Total Sales"].mean()

best_product = (
    combined.groupby("Product")["Total Sales"]
    .sum()
    .idxmax()
)

best_city = (
    combined.groupby("City")["Total Sales"]
    .sum()
    .idxmax()
)


# =====================================
# 7. PRODUCT-WISE REPORT
# =====================================

product_report = (
    combined.groupby("Product")
    .agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Total Sales", "sum")
    )
    .reset_index()
    .sort_values("Total_Revenue", ascending=False)
)


# =====================================
# 8. CITY-WISE REPORT
# =====================================

city_report = (
    combined.groupby("City")
    .agg(
        Total_Revenue=("Total Sales", "sum"),
        Total_Quantity=("Quantity", "sum")
    )
    .reset_index()
    .sort_values("Total_Revenue", ascending=False)
)


# =====================================
# 9. MONTHLY REPORT
# =====================================

combined["Month"] = combined["Date"].dt.strftime("%Y-%m")

monthly_report = (
    combined.groupby("Month")["Total Sales"]
    .sum()
    .reset_index()
)


# =====================================
# 10. TEAM PERFORMANCE
# =====================================

team_report = (
    combined.groupby("Team")
    .agg(
        Total_Orders=("Product", "count"),
        Total_Revenue=("Total Sales", "sum")
    )
    .reset_index()
    .sort_values("Total_Revenue", ascending=False)
)


# =====================================
# 11. SUMMARY REPORT
# =====================================

summary = pd.DataFrame({
    "Metric": [
        "Total Sales",
        "Total Orders",
        "Total Quantity",
        "Average Sales Per Order",
        "Best Selling Product",
        "Best Performing City",
        "Total Files Processed"
    ],

    "Value": [
        round(total_sales, 2),
        total_orders,
        total_quantity,
        round(average_sales, 2),
        best_product,
        best_city,
        len(excel_files)
    ]
})


# =====================================
# 12. EXPORT EXCEL REPORT
# =====================================

with pd.ExcelWriter(
    OUTPUT_FILE,
    engine="openpyxl"
) as writer:

    summary.to_excel(
        writer,
        sheet_name="Summary",
        index=False
    )

    combined.to_excel(
        writer,
        sheet_name="Combined Data",
        index=False
    )

    product_report.to_excel(
        writer,
        sheet_name="Product Report",
        index=False
    )

    city_report.to_excel(
        writer,
        sheet_name="City Report",
        index=False
    )

    monthly_report.to_excel(
        writer,
        sheet_name="Monthly Report",
        index=False
    )

    team_report.to_excel(
        writer,
        sheet_name="Team Report",
        index=False
    )


# =====================================
# 13. EXCEL FORMATTING
# =====================================

wb = load_workbook(OUTPUT_FILE)

for ws in wb.worksheets:

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    for cell in ws[1]:

        cell.font = Font(
            bold=True,
            color="FFFFFF"
        )

        cell.fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78"
        )

        cell.alignment = Alignment(
            horizontal="center"
        )

    for column in ws.columns:

        max_length = 0
        column_letter = column[0].column_letter

        for cell in column:

            if cell.value is not None:
                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        ws.column_dimensions[
            column_letter
        ].width = min(max_length + 3, 35)


# =====================================
# 14. ADD SALES CHART
# =====================================

ws = wb["Product Report"]

chart = BarChart()

chart.title = "Product Wise Sales Report"
chart.x_axis.title = "Products"
chart.y_axis.title = "Total Revenue"

data = Reference(
    ws,
    min_col=3,
    min_row=1,
    max_row=ws.max_row
)

categories = Reference(
    ws,
    min_col=1,
    min_row=2,
    max_row=ws.max_row
)

chart.add_data(data, titles_from_data=True)
chart.set_categories(categories)

ws.add_chart(chart, "E2")


# =====================================
# 15. SAVE FINAL REPORT
# =====================================

wb.save(OUTPUT_FILE)

end_time = time.time()

execution_time = end_time - start_time


# =====================================
# 16. FINAL RESULTS
# =====================================

print("\n" + "=" * 45)
print("AUTOMATION COMPLETED SUCCESSFULLY!")
print("=" * 45)

print(f"Excel Files Processed: {len(excel_files)}")
print(f"Total Records: {total_orders}")

print(f"Total Sales: Rs. {total_sales:,.2f}")

print(f"Best Selling Product: {best_product}")

print(f"Best Performing City: {best_city}")

print(f"Execution Time: {execution_time:.2f} seconds")

print("\nFinal Report Location:")
print(OUTPUT_FILE)

print("\nTASK 8.1 COMPLETED!")
