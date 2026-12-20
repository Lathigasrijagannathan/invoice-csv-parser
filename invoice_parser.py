import csv
import logging
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "input-files" / "practice-data.csv"
OUTPUT_FILE = BASE_DIR / "processed-invoices.csv"
LOG_FILE = BASE_DIR / "parser.log"

logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

REQUIRED_COLUMNS = [
    "invoice_id",
    "date",
    "customer_code",
    "quantity",
    "unit_price",
    "tax_rate"
]


def parse_invoice(row, line_number):
    try:
        invoice_id = row["invoice_id"].strip()
        date_value = datetime.strptime(
            row["date"].strip(), "%d-%m-%Y"
        ).date()
        customer_code = row["customer_code"].strip()
        quantity = int(row["quantity"])
        unit_price = Decimal(row["unit_price"])
        tax_rate = Decimal(row["tax_rate"])

        if not invoice_id:
            raise ValueError("Missing invoice_id")

        if not customer_code:
            raise ValueError("Missing customer_code")

        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if unit_price < 0:
            raise ValueError("Unit price cannot be negative")

        if tax_rate < 0 or tax_rate > 100:
            raise ValueError("Tax rate must be between 0 and 100")

        return {
            "invoice_id": invoice_id,
            "date": date_value.isoformat(),
            "customer_code": customer_code,
            "quantity": quantity,
            "unit_price": str(unit_price),
            "tax_rate": str(tax_rate)
        }

    except (ValueError, KeyError, InvalidOperation) as error:
        logging.error("Line %s: %s", line_number, error)
        return None


def main():
    valid_records = []

    if not INPUT_FILE.exists():
        logging.error("Input file not found: %s", INPUT_FILE)
        print("ERROR: Input CSV file not found.")
        return

    try:
        with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                logging.error("CSV file is empty or has no header")
                print("ERROR: CSV file is empty.")
                return

            missing_columns = [
                col for col in REQUIRED_COLUMNS
                if col not in reader.fieldnames
            ]

            if missing_columns:
                logging.error("Missing columns: %s", missing_columns)
                print("ERROR: Required columns are missing.")
                return

            for line_number, row in enumerate(reader, start=2):
                record = parse_invoice(row, line_number)

                if record is not None:
                    valid_records.append(record)

        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file, fieldnames=REQUIRED_COLUMNS
            )
            writer.writeheader()
            writer.writerows(valid_records)

        logging.info(
            "Parsing completed. Valid records: %s",
            len(valid_records)
        )

        print("Parsing completed successfully!")
        print("Valid records:", len(valid_records))
        print("Output file:", OUTPUT_FILE)
        print("Log file:", LOG_FILE)

    except (OSError, csv.Error) as error:
        logging.exception("File processing failed: %s", error)
        print("ERROR:", error)


if __name__ == "__main__":
    main()