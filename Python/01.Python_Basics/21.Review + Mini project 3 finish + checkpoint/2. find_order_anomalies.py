from pathlib import Path
import csv
from utils import safe_int
def find_order_anomalies(csv_file):

    base_dir =  Path(__file__).parent
    csv_path = csv_file
    full_path = base_dir/csv_path
    print("PATH",full_path)
    warnings = {}
    seen = set()


    with open(full_path, 'r') as data:
        reader = csv.DictReader(data)
        for i in reader:
            id = i['order_id'] 
            if id in seen:
                if id not in warnings:
                    warnings[id] = []
                warnings[id].append('Duplicted ids')
            seen.add(id)

            cust_id = i['customer_id']
            if cust_id == "":
                if id not in warnings:
                    warnings[id]=[]
                warnings[id].append("Invalid/empty customer id")

            amount = safe_int(i['amount'])
            if amount is None:
               if id not in warnings:
                   warnings[id] = []
               warnings[id].append("Invalid Amount")

            elif amount < 0:
                if id not in warnings:
                    warnings[id] = []
                warnings[id].append('Amount can not be nagative')

        return warnings
                


print(find_order_anomalies('0.1 orders.csv'))
warnings = find_order_anomalies("0.1 orders.csv")

# A duplicate ID gets one warning.
assert warnings["102"] == ["Duplicted ids"]

# Both warnings for the same order are preserved.
assert warnings["103"] == [
    "Invalid/empty customer id",
    "Amount can not be nagative",
]

# An invalid amount is reported and later rows are still checked.
assert warnings["105"] == ["Invalid Amount"]
assert warnings["106"] == ["Amount can not be nagative"]
assert warnings["107"] == ["Amount can not be nagative"]

# Valid orders are absent from the report.
assert "101" not in warnings
assert "104" not in warnings

print("All anomaly checks passed.")