from employee import Employee
from operations import (
    add_employee,
    view_employees,
    search_employee,
    update_employee,
    delete_employee
)

from validation import (
    get_valid_email,
    get_valid_phone,
    get_valid_salary,
    get_valid_employee_id,
    get_valid_joining_date
)


def display_menu():
    print("\n" + "=" * 50)
    print("      EMPLOYEE MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")


while True:

    display_menu()

    choice = input("Enter your choice: ")

    if choice == "1":

        print("\n--- Add Employee ---")

        name = input("Enter Name: ")
        email = get_valid_email()
        phone = get_valid_phone()
        department = input("Enter Department: ")
        salary = get_valid_salary()
        joining_date = get_valid_joining_date()

        employee = Employee(
            name,
            email,
            phone,
            department,
            salary,
            joining_date
        )

        add_employee(employee)

    elif choice == "2":

        print("\n--- Employee List ---")
        view_employees()

    elif choice == "3":

        print("\n--- Search Employee ---")
        emp_id = get_valid_employee_id()
        search_employee(emp_id)

    elif choice == "4":

        print("\n--- Update Employee Salary ---")

        emp_id = get_valid_employee_id()
        new_salary = get_valid_salary()

        update_employee(emp_id, new_salary)

    elif choice == "5":

        print("\n--- Delete Employee ---")

        emp_id = get_valid_employee_id()
        delete_employee(emp_id)

    elif choice == "6":

        print("\nThank You for using Employee Management System.")
        break

    else:

        print("Invalid choice. Please try again.")