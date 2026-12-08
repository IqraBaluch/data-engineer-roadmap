"""Read order records, write valid and rejected rows to separate CSVs,
and report the valid order count and total amount per customer.
"""

import csv
from utils import safe_int

counter = 0
names = []
totals = {}

try:
    with open("0.data.csv", "r") as file:
        reader = csv.DictReader(file)

        # Reuse the input column names and order in both output files.
        with open("1.1. rejects.csv", "w", newline="") as reject_file:
            writer = csv.DictWriter(reject_file, fieldnames=reader.fieldnames)
            writer.writeheader()

            with open("1.2. cleaned.csv", "w", newline="") as cleaned_file:
                write_csv = csv.DictWriter(
                    cleaned_file, fieldnames=reader.fieldnames
                )
                write_csv.writeheader()

                for i in reader:
                    print(i)
                    customer = i["customer"]
                    amount = safe_int(i["amount"])

                    # Save invalid rows before skipping the clean write and totals.
                    if amount is None:
                        writer.writerow(i)
                        continue

                    write_csv.writerow(i)

                    # Start each customer's running total at zero.
                    total = totals.get(customer, 0) + amount
                    totals[customer] = total
                    counter += 1

except FileNotFoundError:
    print("File not found")
else:
    # Show the summary only after processing succeeds.
    print("Total orders:", counter)
    print("Amount by order: ", totals)

# Check that zero is valid and invalid text returns None.
assert safe_int("0") == 0
assert safe_int("unknown") is None