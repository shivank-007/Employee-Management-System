# Employee Management System

A console-based Employee Management System developed using **Python** and **MySQL**. This project allows users to manage employee records through CRUD (Create, Read, Update, Delete) operations.

---

## Features

- Add Employee
- View All Employees
- Search Employee by ID
- Update Employee Salary
- Delete Employee
- Input Validation
- Exception Handling
- Menu-Driven Interface

---

## Technologies Used

- Python
- MySQL
- mysql-connector-python
- Object-Oriented Programming (OOP)
- Git
- GitHub

---

## Project Structure

```
EmployeeManagementSystem/
│
├── main.py
├── operations.py
├── employee.py
├── database.py
├── validation.py
├── employee_db.sql
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Database Schema

Table: employees

| Column | Type |
|--------|------|
| emp_id | INT (Primary Key, Auto Increment) |
| name | VARCHAR(100) |
| email | VARCHAR(100) UNIQUE |
| phone | VARCHAR(15) |
| department | VARCHAR(50) |
| salary | DECIMAL(10,2) |
| joining_date | DATE |

---

## Installation

1. Clone the repository

```bash
git clone <repository-url>
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Create the MySQL database

Run the `employee_db.sql` file.

4. Update database credentials in `database.py`

```python
host="localhost"
user="root"
password="YOUR_PASSWORD"
database="employee_db"
```

5. Run the project

```bash
python main.py
```

---

## Future Enhancements

- Login Authentication
- Update Multiple Fields
- Export Data to Excel
- Search by Department
- GUI Version using Tkinter
- Web Version using Flask or Django

---

## Author

Shivank