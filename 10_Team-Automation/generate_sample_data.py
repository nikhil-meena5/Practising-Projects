
import pandas as pd
import random
from pathlib import Path
from datetime import datetime, timedelta

# Project folder
BASE_DIR = Path(__file__).resolve().parent
INPUT_FOLDER = BASE_DIR / "input_files"

# Create folder if not exists
INPUT_FOLDER.mkdir(exist_ok=True)

# Sample data
products = {
    "Laptop": 45000,
    "Mouse": 500,
    "Keyboard": 1200,
    "Monitor": 12000,
    "Headphones": 2500,
    "Printer": 8500,
    "Webcam": 1800
}

cities = [
    "Jaipur",
    "Delhi",
    "Mumbai",
    "Pune",
    "Bangalore",
    "Hyderabad"
]

# Generate 5 team Excel files
for team_number in range(1, 6):

    records = []

    for i in range(100):

        product = random.choice(list(products.keys()))

        quantity = random.randint(1, 10)

        price = products[product]

        random_days = random.randint(0, 6)

        date = datetime(2026, 12, 1) + timedelta(
            days=random_days
        )

        city = random.choice(cities)

        records.append({
            "Date": date,
            "Product": product,
            "Quantity": quantity,
            "Price": price,
            "City": city
        })

    # Convert into DataFrame
    df = pd.DataFrame(records)

    # Excel filename
    filename = (
        INPUT_FOLDER /
        f"sales_team_{team_number}.xlsx"
    )

    # Save Excel file
    df.to_excel(filename, index=False)

    print(f"Created: {filename.name}")

print("\nAll 5 Excel files created successfully!")
print("Total records generated: 500")
