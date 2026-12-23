
import csv
import re
from datetime import datetime


REQUIRED_FIELDS = [
    "employee_id",
    "first_name",
    "last_name",
    "email",
    "hire_date",
    "event_reason",
    "location"
]


def validate_employee(employee):
    errors = []

    # Check mandatory fields
    for field in REQUIRED_FIELDS:
        if not employee.get(field, "").strip():
            errors.append(f"Missing mandatory field: {field}")

    # Validate email
    email = employee.get("email", "").strip()

    if email and not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        errors.append("Invalid email address")

    # Validate hire date (YYYY-MM-DD)
    hire_date = employee.get("hire_date", "").strip()

    if hire_date:
        try:
            datetime.strptime(hire_date, "%Y-%m-%d")
        except ValueError:
            errors.append("Invalid hire date. Use YYYY-MM-DD")

    return errors


def validate_csv(file_path):
    seen_ids = set()
    total = 0
    valid = 0

    with open(file_path, mode="r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file has no header row")

        missing_columns = set(REQUIRED_FIELDS) - set(reader.fieldnames)

        if missing_columns:
            raise ValueError(
                "Missing CSV columns: " + ", ".join(sorted(missing_columns))
            )

        for row_number, employee in enumerate(reader, start=2):
            total += 1
            errors = validate_employee(employee)

            employee_id = employee.get("employee_id", "").strip()

            if employee_id:
                if employee_id in seen_ids:
                    errors.append("Duplicate employee ID")
                else:
                    seen_ids.add(employee_id)

            if errors:
                print(f"Row {row_number}: INVALID")
                for error in errors:
                    print(f"  - {error}")
            else:
                valid += 1
                print(f"Row {row_number}: VALID")

    print("\n--- Validation Summary ---")
    print(f"Total records: {total}")
    print(f"Valid records: {valid}")
    print(f"Invalid records: {total - valid}")


if __name__ == "__main__":
    validate_csv("sample_employees.csv")
