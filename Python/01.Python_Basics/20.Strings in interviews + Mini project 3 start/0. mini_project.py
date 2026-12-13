# anomaly detection

import csv
from pathlib import Path
from utils import safe_int

base_dir = Path(__file__).parent
csv_path = "0.1 orders.csv"
full_path = base_dir/csv_path


with open(full_path, 'r') as data:
    reader = csv.DictReader(data)

    seen = set()

    for i in reader:
        id = i['order_id']

        #print(id)
        if id in seen:
            print("Duplicate ID: ", id)
        seen.add(id)

        cust_id = i['customer_id']

        if cust_id == "":
            print("Missing customer id for order id: ", id)
        amount  = safe_int(i['amount'])
        if amount is None:
            print("Invalid amount", i['amount'], "ORDER ID", id)
        elif amount < 0:
            print("Amount can not be negative!", "AMOUNT",amount, "ORDER ID",id)

    # print(seen)
