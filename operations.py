from database import get_connection


def print_employee(employee):
    print("=" * 50)
    print(f"Employee ID   : {employee[0]}")
    print(f"Name          : {employee[1]}")
    print(f"Email         : {employee[2]}")
    print(f"Phone         : {employee[3]}")
    print(f"Department    : {employee[4]}")
    print(f"Salary        : ₹{employee[5]}")
    print(f"Joining Date  : {employee[6]}")
    print("=" * 50)


def add_employee(employee):
    connection = get_connection()

    if connection is None:
        print("Database connection failed.")
        return

    cursor = connection.cursor()

    query = """
    INSERT INTO employees
    (name, email, phone, department, salary, joining_date)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        employee.name,
        employee.email,
        employee.phone,
        employee.department,
        employee.salary,
        employee.joining_date
    )

    try:
        cursor.execute(query, values)
        connection.commit()
        print("✅ Employee added successfully.")

    except Exception as e:
        if "Duplicate entry" in str(e):
            print("❌ Email already exists.")
        else:
            print("❌ Error:", e)

    finally:
        cursor.close()
        connection.close()


def view_employees():

    connection = get_connection()

    if connection is None:
        print("Database connection failed.")
        return

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM employees")

    employees = cursor.fetchall()

    if not employees:
        print("No employee records found.")

    else:

        for employee in employees:
            print_employee(employee)

    cursor.close()
    connection.close()


def search_employee(emp_id):

    connection = get_connection()

    if connection is None:
        print("Database connection failed.")
        return

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM employees WHERE emp_id=%s",
        (emp_id,)
    )

    employee = cursor.fetchone()

    if employee:
        print_employee(employee)

    else:
        print("❌ Employee not found.")

    cursor.close()
    connection.close()


def update_employee(emp_id, new_salary):

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    query = """
    UPDATE employees
    SET salary=%s
    WHERE emp_id=%s
    """

    cursor.execute(query, (new_salary, emp_id))

    connection.commit()

    if cursor.rowcount > 0:
        print("✅ Salary updated successfully.")

    else:
        print("❌ Employee not found.")

    cursor.close()
    connection.close()


def delete_employee(emp_id):

    connection = get_connection()

    if connection is None:
        return

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM employees WHERE emp_id=%s",
        (emp_id,)
    )

    connection.commit()

    if cursor.rowcount > 0:
        print("✅ Employee deleted successfully.")

    else:
        print("❌ Employee not found.")

    cursor.close()
    connection.close()