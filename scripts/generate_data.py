
import csv
import random
from datetime import date, timedelta
from pathlib import Path

# Make results reproducible
random.seed(42)

# Find the project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_FILE = PROJECT_DIR / "data" / "raw" / "transactions_raw.csv"

products = [
    ("BK-001", "The Great Gatsby", 12.99),
    ("BK-002", "Atomic Habits", 18.50),
    ("BK-003", "The Psychology of Money", 15.99),
    ("BK-004", "Harry Potter", 22.00),
    ("BK-005", "Rich Dad Poor Dad", 14.50),
    ("BK-006", "Deep Work", 17.25),
    ("BK-007", "Ikigai", 13.99),
    ("BK-008", "The Alchemist", 11.50),
]

payment_methods = ["Cash", "Card", "Online", "Gift Card"]

transactions = []

start_date = date(2026, 1, 1)

# Generate 1,000 sample transactions
for i in range(1, 1001):

    product_code, product_name, price = random.choice(products)

    quantity = random.randint(1, 4)
    unit_price = price
    amount = round(quantity * unit_price, 2)

    transaction_date = start_date + timedelta(
        days=random.randint(0, 330)
    )

    customer_id = f"CUST-{random.randint(1, 250):04d}"

    # Introduce inconsistent formatting
    if random.random() < 0.08:
        customer_id = customer_id.lower()

    if random.random() < 0.08:
        customer_id = f" {customer_id} "

    if random.random() < 0.10:
        product_code = product_code.lower()

    if random.random() < 0.08:
        product_code = f" {product_code} "

    payment_method = random.choice(payment_methods)

    transactions.append({
        "transaction_id": f"TXN-{i:05d}",
        "transaction_date": transaction_date.isoformat(),
        "customer_id": customer_id,
        "product_code": product_code,
        "product_name": product_name,
        "quantity": quantity,
        "unit_price": unit_price,
        "transaction_amount": amount,
        "payment_method": payment_method
    })

# Introduce missing values deliberately
for row in random.sample(transactions, 15):
    row["customer_id"] = ""

for row in random.sample(transactions, 10):
    row["product_code"] = ""

for row in random.sample(transactions, 8):
    row["payment_method"] = ""

for row in random.sample(transactions, 5):
    row["transaction_date"] = ""

# Introduce 20 duplicate transactions
duplicates = random.sample(transactions, 20)
transactions.extend([row.copy() for row in duplicates])

# Save raw transactions to CSV
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=transactions[0].keys()
    )
    writer.writeheader()
    writer.writerows(transactions)

print("Sample data generated successfully!")
print(f"Total transactions: {len(transactions)}")
print(f"Output file: {OUTPUT_FILE}")
