
import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin
from openpyxl import load_workbook
from openpyxl.styles import PatternFill, Font

# Website URL
url = "https://books.toscrape.com/catalogue/page-1.html"

# Store all books
books = []

# Convert text ratings into numbers
rating_dict = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

print("Starting web scraping...\n")

page_number = 1

# Scrape all pages automatically
while url:

    print(f"Scraping page {page_number}...")

    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=20
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Find all book containers
    all_books = soup.select("article.product_pod")

    for book in all_books:

        # Extract book name
        name = book.select_one("h3 a")["title"]

        # Extract price
        price_text = book.select_one("p.price_color").text
        price = float(price_text.replace("£", "").replace("Â", ""))

        # Extract rating
        rating_text = book.select_one("p.star-rating")["class"][1]
        rating = rating_dict[rating_text]

        books.append({
            "Name": name,
            "Price": price,
            "Rating": rating
        })

    # Find next page
    next_button = soup.select_one("li.next a")

    if next_button:
        url = urljoin(url, next_button["href"])
        page_number += 1
    else:
        url = None

# Convert data into DataFrame
df = pd.DataFrame(books)

# Sort books by price (lowest to highest)
df = df.sort_values(by="Price", ascending=True)

# Save to Excel
output_file = "books_data.xlsx"
df.to_excel(output_file, index=False)

# Open Excel file for formatting
workbook = load_workbook(output_file)
sheet = workbook.active

# Format headings
for cell in sheet[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(
        start_color="305496",
        end_color="305496",
        fill_type="solid"
    )

# Highlight books under £20
highlight_fill = PatternFill(
    start_color="C6EFCE",
    end_color="C6EFCE",
    fill_type="solid"
)

for row in range(2, sheet.max_row + 1):

    price = sheet.cell(row=row, column=2).value

    if price < 20:
        for col in range(1, 4):
            sheet.cell(row=row, column=col).fill = highlight_fill

# Adjust column widths
sheet.column_dimensions["A"].width = 55
sheet.column_dimensions["B"].width = 15
sheet.column_dimensions["C"].width = 15

# Enable filters and freeze heading
sheet.auto_filter.ref = sheet.dimensions
sheet.freeze_panes = "A2"

workbook.save(output_file)

# Final report
print("\nScraping completed successfully!")
print("--------------------------------")
print("Total pages scraped:", page_number)
print("Total books collected:", len(df))
print("Excel file saved:", output_file)
print("\nFirst 5 records:")
print(df.head())
print("\nCheapest book price:", df["Price"].min())
print("Most expensive book price:", df["Price"].max())

