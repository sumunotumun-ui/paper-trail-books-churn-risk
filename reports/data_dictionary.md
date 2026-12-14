# Paper Trail Books – Data Dictionary

This document describes the cleaned customer transaction dataset.

|Column|Data Type|Description|
|-|-|-|
|transaction\_id|String|Transaction reference|
|transaction\_date|Date|Transaction date in YYYY-MM-DD format|
|customer\_id|String|Customer identification code; blank when unavailable. Transactions with blank IDs cannot be linked to a specific customer and are excluded from per-customer churn features. |
|product\_code|String|Standardised book product code; blank when unavailable|
|product\_name|String|Name of the book purchased|
|quantity|Integer|Number of books purchased|
|unit\_price|Float|Price of one book|
|transaction\_amount|Float|Total transaction value|
|payment\_method|String|Payment method; Unknown when unavailable|

## Cleaning Decisions

* Exact duplicate rows removed.
* Customer IDs trimmed and converted to uppercase.
* Product codes trimmed and converted to uppercase.
* Missing customer IDs retained as blank.
* Missing product codes retained as blank.
* Missing payment methods replaced with Unknown.
* Missing or invalid dates removed.
* Invalid numeric transaction records removed.
* Transactions with blank customer IDs are retained in the dataset but excluded from per-customer feature calculations because they cannot be linked to an individual customer.

## Dataset Information

* Source: Simulated Paper Trail Books transactions.
* Original records: 1020.
* Cleaned records: 995.
* Removed records: 25.

