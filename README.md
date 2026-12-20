Invoice CSV Parser

Project Overview

This project is a Python-based CSV parser that reads invoice data, validates records, and generates processed output.

Project Structure

Passive Voice CSV/
├── input-files/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   └── validation-template.csv
├── src/
│   └── invoice_parser.py
├── processed-invoices.csv
├── parser.log
└── README.md

Features

- Reads invoice data from a CSV file.
- Validates invoice records.
- Rejects invalid records.
- Generates a processed CSV output.
- Records processing information and errors in a log file.

Requirements

- Python 3
- pandas

How to Run

Open the project folder in Terminal and execute:

python src/invoice_parser.py

Validation Tests

- T01: Normal input – PASS
- T02: Missing input – PASS
- T03: Constraint validation – PASS

Output Files

- "processed-invoices.csv" – Processed valid invoice records.
- "parser.log" – Processing information and error messages.

Status

Project testing completed successfully.
