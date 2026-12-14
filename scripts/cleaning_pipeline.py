import sys
import pandas as pd
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = PROJECT_DIR / "data" / "raw" / "transactions_raw.csv"
CLEAN_FILE = PROJECT_DIR / "data" / "processed" / "transactions_cleaned.csv"
REPORT_FILE = PROJECT_DIR / "reports" / "cleaning_report.md"
DICTIONARY_FILE = PROJECT_DIR / "reports" / "data_dictionary.md"


REQUIRED_COLUMNS = [
    "transaction_id", "transaction_date", "customer_id",
    "product_code", "product_name", "quantity",
    "unit_price", "transaction_amount", "payment_method"
]


def clean_transactions(input_file=RAW_FILE):

    print("Starting transaction cleaning pipeline...")

    if not Path(input_file).is_file():
        raise FileNotFoundError(f"Input file not found: {input_file}")

    try:
        df = pd.read_csv(input_file)
    except Exception as error:
        raise ValueError(f"Could not read input CSV: {error}") from error

    if df.empty:
        raise ValueError("Input CSV contains no transactions.")

    missing_columns = [
        col for col in REQUIRED_COLUMNS if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Malformed input: missing required columns: {missing_columns}"
        )


    before = len(df)

    report = [
        "# Paper Trail Books – Cleaning Report",
        "",
        "## 1. Initial Data",
        f"- Total raw transactions: {before}",
        "",
        "## 2. Cleaning Steps and Row Counts",
        "",
        "| Cleaning rule | Before | After | Result |",
        "|---|---:|---:|---|"
    ]

    # 1. Remove exact duplicate records
    duplicates = int(df.duplicated().sum())
    df = df.drop_duplicates().copy()
    after_duplicates = len(df)

    report.append(
        f"| Remove exact duplicate rows | {before} | {after_duplicates} | "
        f"{duplicates} duplicates removed |"
    )

    # 2. Standardise customer IDs
    missing_customer = (
        df["customer_id"].isna()
        | df["customer_id"].astype("string").str.strip().eq("")
    )

    df["customer_id"] = (
        df["customer_id"].astype("string").str.strip().str.upper()
    ).replace("", pd.NA)

    after_customer = len(df)

    report.append(
        f"| Standardise customer IDs | {after_duplicates} | {after_customer} | "
        f"{int(missing_customer.sum())} missing IDs retained |"
    )

    # 3. Standardise product codes
    missing_product = (
        df["product_code"].isna()
        | df["product_code"].astype("string").str.strip().eq("")
    )

    df["product_code"] = (
        df["product_code"].astype("string").str.strip().str.upper()
    ).replace("", pd.NA)

    after_product = len(df)

    report.append(
        f"| Standardise product codes | {after_customer} | {after_product} | "
        f"{int(missing_product.sum())} missing codes retained |"
    )

    # 4. Handle missing payment methods
    missing_payment = (
        df["payment_method"].isna()
        | df["payment_method"].astype("string").str.strip().eq("")
    )

    df["payment_method"] = (
        df["payment_method"].astype("string").str.strip()
    ).replace("", pd.NA).fillna("Unknown")

    after_payment = len(df)

    report.append(
        f"| Replace missing payment methods | {after_product} | {after_payment} | "
        f"{int(missing_payment.sum())} values replaced with Unknown |"
    )

    # 5. Validate transaction dates
    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"], errors="coerce"
    )

    missing_dates = int(df["transaction_date"].isna().sum())
    df = df.dropna(subset=["transaction_date"]).copy()
    after_dates = len(df)

    report.append(
        f"| Remove missing/invalid dates | {after_payment} | {after_dates} | "
        f"{missing_dates} rows removed |"
    )

    # 6. Validate numeric columns
    for column in ["quantity", "unit_price", "transaction_amount"]:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    numeric_before = len(df)

    df = df.dropna(
        subset=["quantity", "unit_price", "transaction_amount"]
    ).copy()

    df = df[
        (df["quantity"] > 0)
        & (df["unit_price"] >= 0)
        & (df["transaction_amount"] >= 0)
    ].copy()

    invalid_numeric = numeric_before - len(df)
    after_numeric = len(df)

    report.append(
        f"| Remove invalid numeric values | {numeric_before} | {after_numeric} | "
        f"{invalid_numeric} rows removed |"
    )

    df["transaction_date"] = df["transaction_date"].dt.strftime("%Y-%m-%d")

    # 7. Save cleaned CSV
    CLEAN_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN_FILE, index=False)

    after = len(df)

    report.extend([
        "",
        "## 3. Final Results",
        f"- Raw rows: {before}",
        f"- Cleaned rows: {after}",
        f"- Total rows removed: {before - after}",
        f"- Rows retained: {after}",
        "",
        "## 4. Data Retention Notes",
        f"- Missing customer IDs retained: {int(missing_customer.sum())}",
        f"- Missing product codes retained: {int(missing_product.sum())}",
        f"- Missing payment methods replaced with Unknown: {int(missing_payment.sum())}",
        "- Invalid dates and numeric records were removed according to the cleaning rules."
    ])

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPORT_FILE.write_text("\n".join(report), encoding="utf-8")

    # 8. Generate data dictionary automatically
    dictionary = """# Paper Trail Books – Data Dictionary

This document describes the cleaned customer transaction dataset.

| Column | Data Type | Description |
|---|---|---|
| transaction_id | String | Transaction reference |
| transaction_date | Date | Transaction date in YYYY-MM-DD format |
| customer_id | String | Customer identification code; blank when unavailable |
| product_code | String | Standardised book product code; blank when unavailable |
| product_name | String | Name of the book purchased |
| quantity | Integer | Number of books purchased |
| unit_price | Float | Price of one book |
| transaction_amount | Float | Total transaction value |
| payment_method | String | Payment method; Unknown when unavailable |

## Cleaning Decisions

- Exact duplicate rows removed.
- Customer IDs trimmed and converted to uppercase.
- Product codes trimmed and converted to uppercase.
- Missing customer IDs retained as blank.
- Missing product codes retained as blank.
- Missing payment methods replaced with Unknown.
- Missing or invalid dates removed.
- Invalid numeric transaction records removed.

## Dataset Information

- Source: Simulated Paper Trail Books transactions.
- Original records: {before}.
- Cleaned records: {after}.
- Removed records: {removed}.
""".format(before=before, after=after, removed=before - after)

    DICTIONARY_FILE.write_text(dictionary, encoding="utf-8")

    print("\nCleaning completed successfully!")
    print(f"Raw transactions: {before}")
    print(f"Cleaned transactions: {after}")
    print(f"Rows removed: {before - after}")
    print(f"Cleaned CSV: {CLEAN_FILE}")
    print(f"Cleaning report: {REPORT_FILE}")
    print(f"Data dictionary: {DICTIONARY_FILE}")

    return df

if __name__ == "__main__":
    try:
        input_file = sys.argv[1] if len(sys.argv) > 1 else RAW_FILE
        clean_transactions(input_file)

    except Exception as error:
        print(f"\nERROR: {error}")
        raise SystemExit(1)
