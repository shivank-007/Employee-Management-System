import re
from datetime import datetime


def get_valid_email():
    while True:
        email = input("Enter Email: ")

        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

        if re.match(pattern, email):
            return email

        print("❌ Invalid email format.")


def get_valid_phone():
    while True:
        phone = input("Enter Phone: ")

        if phone.isdigit() and len(phone) == 10:
            return phone

        print("❌ Please enter a valid 10-digit phone number.")


def get_valid_salary():
    while True:
        try:
            salary = float(input("Enter Salary: "))

            if salary < 0:
                print("❌ Salary cannot be negative.")
            else:
                return salary

        except ValueError:
            print("❌ Please enter a valid salary.")


def get_valid_employee_id():
    while True:
        try:
            emp_id = int(input("Enter Employee ID: "))

            if emp_id > 0:
                return emp_id

            print("❌ Employee ID must be greater than 0.")

        except ValueError:
            print("❌ Please enter a valid number.")


def get_valid_joining_date():
    while True:
        joining_date = input("Enter Joining Date (YYYY-MM-DD): ")

        try:
            datetime.strptime(joining_date, "%Y-%m-%d")
            return joining_date

        except ValueError:
            print("❌ Invalid date format. Use YYYY-MM-DD.")