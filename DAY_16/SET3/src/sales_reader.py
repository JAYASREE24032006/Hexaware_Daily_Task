import csv
from math import isfinite
from datetime import date
from src.EXCEPTION import DataQualityError


def read_sales(filename):
    sales = []
    with open(filename, encoding="utf-8") as file:
        for row in csv.DictReader(file):
            try:
                if not row["price"] or not row["price"].strip():
                    raise DataQualityError("Missing price")
                price = float(row["price"])
                quantity = int(row["quantity"])
                if not isfinite(price) or price < 0 or quantity <= 0:
                    raise DataQualityError("Invalid price or quantity")
                date.fromisoformat(row["date"])
                row.update(price=price, quantity=quantity,
                           revenue=round(price * quantity, 2))
            except (DataQualityError, ValueError, TypeError, KeyError) as e:
                print(f"Order {row.get('order_id')}: {e}")
            else:
                sales.append(row)
    return sales
