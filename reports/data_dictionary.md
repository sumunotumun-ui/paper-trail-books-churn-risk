# Paper Trail Books – Data Dictionary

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
- Original records: 1020.
- Cleaned records: 995.
- Removed records: 25.
