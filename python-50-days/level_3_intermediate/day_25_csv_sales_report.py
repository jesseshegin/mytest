"""
Day 25 - CSV: a sales report
You will learn: reading and writing spreadsheet-style data.
"""

import csv
from collections import defaultdict
from io import StringIO

# StringIO acts like an open file. For a real file you would write:
#   with open("sales.csv", newline="", encoding="utf-8") as file:
SALES = StringIO("""\
date,region,product,units,price
2026-01-03,North,Pen,100,1.50
2026-01-04,South,Notebook,40,3.00
2026-01-09,North,Notebook,25,3.00
2026-01-11,South,Pen,200,1.50
2026-01-15,East,Pen,oops,1.50
""")

revenue = defaultdict(float)     # missing keys start at 0.0
bad_rows = 0

for row in csv.DictReader(SALES):       # each row is a dictionary
    try:
        amount = int(row["units"]) * float(row["price"])   # CSV is all text
    except ValueError:
        bad_rows += 1                   # real data is messy: expect it
        continue
    revenue[row["region"]] += amount

report = StringIO()
writer = csv.writer(report, lineterminator="\n")
writer.writerow(["region", "revenue"])
for region, amount in sorted(revenue.items(), key=lambda x: x[1], reverse=True):
    writer.writerow([region, f"{amount:.2f}"])

print(report.getvalue())
print("Rows skipped:", bad_rows)

# YOUR TURN
# 1. Report revenue per product instead of per region.
# 2. Export a spreadsheet of your own as CSV and read it.
# 3. Write the report to a real file and open it in Excel or Google Sheets.
