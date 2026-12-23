
import unittest

from employee_validator import validate_employee


class TestEmployeeValidator(unittest.TestCase):

    def setUp(self):
        self.valid_employee = {
            "employee_id": "1001",
            "first_name": "Rahul",
            "last_name": "Sharma",
            "email": "rahul@example.com",
            "hire_date": "2026-01-15",
            "event_reason": "HIRE",
            "location": "Hyderabad"
        }

    def test_valid_employee(self):
        errors = validate_employee(self.valid_employee)
        self.assertEqual(errors, [])

    def test_missing_employee_id(self):
        employee = self.valid_employee.copy()
        employee["employee_id"] = ""

        errors = validate_employee(employee)

        self.assertTrue(
            any("employee_id" in error for error in errors)
        )

    def test_invalid_email(self):
        employee = self.valid_employee.copy()
        employee["email"] = "invalid-email"

        errors = validate_employee(employee)

        self.assertIn("Invalid email address", errors)

    def test_invalid_hire_date(self):
        employee = self.valid_employee.copy()
        employee["hire_date"] = "2026-15-40"

        errors = validate_employee(employee)

        self.assertIn(
            "Invalid hire date. Use YYYY-MM-DD",
            errors
        )


if __name__ == "__main__":
    unittest.main()
