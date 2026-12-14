# Paper Trail Books – Cleaning Report

## 1. Initial Data
- Total raw transactions: 1020

## 2. Cleaning Steps and Row Counts

| Cleaning rule | Before | After | Result |
|---|---:|---:|---|
| Remove exact duplicate rows | 1020 | 1000 | 20 duplicates removed |
| Standardise customer IDs | 1000 | 1000 | 15 missing IDs retained |
| Standardise product codes | 1000 | 1000 | 10 missing codes retained |
| Replace missing payment methods | 1000 | 1000 | 8 values replaced with Unknown |
| Remove missing/invalid dates | 1000 | 995 | 5 rows removed |
| Remove invalid numeric values | 995 | 995 | 0 rows removed |

## 3. Final Results
- Raw rows: 1020
- Cleaned rows: 995
- Total rows removed: 25
- Rows retained: 995

## 4. Data Retention Notes
- Missing customer IDs retained: 15
- Missing product codes retained: 10
- Missing payment methods replaced with Unknown: 8
- Invalid dates and numeric records were removed according to the cleaning rules.