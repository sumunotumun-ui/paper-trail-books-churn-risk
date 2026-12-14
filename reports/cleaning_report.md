# Paper Trail Books – Cleaning Report

Total raw transactions: 1020

## 1. Duplicate Removal
- Rule: Remove exact duplicate transaction rows.
- Duplicates found: 20
- Rows after removal: 1000

## 2. Customer ID Standardisation
- Rule: Trim spaces and convert to uppercase.
- Missing customer IDs retained: 15

## 3. Product Code Standardisation
- Rule: Trim spaces and convert to uppercase.
- Missing product codes retained: 10

## 4. Missing Values and Validation
- Missing payment methods replaced with Unknown: 8
- Rows removed due to missing/invalid dates: 5
- Rows removed due to invalid numeric values: 0
- Missing customer IDs retained: 15
- Missing product codes retained: 10

## 5. Final Results
- Raw rows: 1020
- Cleaned rows: 995
- Total rows removed: 25
- Rows retained: 995