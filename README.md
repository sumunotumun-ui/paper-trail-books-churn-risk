\# Paper Trail Books – Churn Risk \& Retention Playbook



\## Task 1: Reproducible Customer-Transaction Pipeline



\### 1. Project Overview



This project builds a reproducible data pipeline for Paper Trail Books.



The pipeline generates sample customer-transaction data, cleans the data, applies standardisation rules, and produces a cleaned CSV file, cleaning report, and data dictionary.



The purpose is to prepare reliable transaction data for future customer churn and retention analysis.



\### 2. Project Structure



```text

paper-trail-books-churn-risk/

│

├── data/

│   ├── raw/

│   │   └── transactions\_raw.csv

│   └── processed/

│       └── transactions\_cleaned.csv

│

├── reports/

│   ├── cleaning\_report.md

│   └── data\_dictionary.md

│

├── scripts/

│   ├── generate\_data.py

│   └── cleaning\_pipeline.py

│

├── tests/

│   ├── fixtures/

│   │   └── malformed.csv

│   └── test\_pipeline.py

│

├── requirements.txt

└── run\_pipeline.py

```



\### 3. Installation and Setup



Requirements:

\- Python 3

\- Pandas



Install dependencies:



```bash

python -m pip install -r requirements.txt

```



\### 4. Running the Pipeline



Run the complete pipeline with one command:



```bash

python run\_pipeline.py

```



This command:

1\. Generates sample transaction data.

2\. Runs the cleaning pipeline.

3\. Produces the cleaned transaction CSV.

4\. Generates the cleaning report.

5\. Generates the data dictionary.



\### 5. Data Cleaning Rules



The pipeline applies the following cleaning rules:



| Cleaning rule | Action |

|---|---|

| Duplicate records | Remove exact duplicate rows |

| Customer IDs | Remove extra spaces and convert to uppercase |

| Product codes | Remove extra spaces and convert to uppercase |

| Missing customer IDs | Retain records and leave IDs blank |

| Missing product codes | Retain records and leave codes blank |

| Missing payment methods | Replace with `Unknown` |

| Missing or invalid dates | Remove affected records |

| Invalid numeric values | Remove invalid records |

| Quantity | Must be greater than zero |

| Unit price | Must be zero or greater |

| Transaction amount | Must be zero or greater |



\### 6. Cleaning Results



The sample dataset contains 1,020 transaction rows before cleaning.



| Description | Count |

|---|---:|

| Original rows | 1,020 |

| Exact duplicates removed | 20 |

| Rows after duplicate removal | 1,000 |

| Rows with missing customer IDs retained | 15 |

| Rows with missing product codes retained | 10 |

| Missing payment methods replaced | 8 |

| Missing or invalid dates removed | 5 |

| Invalid numeric rows removed | 0 |

| Final cleaned rows | 995 |

| Total rows removed | 25 |



Missing customer IDs are deliberately retained rather than silently deleted.



Detailed results are available in `reports/cleaning\_report.md`.



\### 7. Data Dictionary



The pipeline automatically generates `reports/data\_dictionary.md`.



It describes the transaction fields, their meanings, and the cleaning decisions applied to each field.



\### 8. Testing Malformed Input



The pipeline validates that the input CSV contains all required columns.



A malformed CSV fixture is available at:



`tests/fixtures/malformed.csv`



Run the malformed-input test:



```bash

python -m unittest discover -s tests -p "test\_\*.py" -v

```



Expected result:



```text

test\_malformed\_input\_fails\_with\_clear\_error ... ok



Ran 1 test



OK

```



The pipeline can also be tested directly using:



```bash

python scripts/cleaning\_pipeline.py tests/fixtures/malformed.csv

```



Expected error:



```text

ERROR: Malformed input: missing required columns: \[...]

```



The command exits with a non-zero exit code (`1`), confirming that malformed input is rejected.



\### 9. Project Decisions



\- Sample data is generated using a fixed random seed for reproducibility.

\- Missing customer IDs are retained to avoid losing potentially useful transaction records.

\- Missing product codes are retained and documented.

\- Missing payment methods are labelled `Unknown`.

\- Invalid dates and numeric records are removed according to the cleaning rules.

\- The cleaning report records the counts before and after cleaning.



\### 10. Task 1 Deliverables



\- Reproducible sample data generation.

\- Automated transaction cleaning pipeline.

\- Cleaned transaction CSV.

\- Cleaning report.

\- Automatically generated data dictionary.

\- Malformed-input validation.

\- Automated malformed-input test.



\*\*Task 1 focuses on preparing reliable, reproducible customer-transaction data for future churn-risk analysis.\*\*

