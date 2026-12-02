
import sqlite3
import pandas as pd
from datetime import datetime

DB_NAME = "employees.db"

# ---------------- DATABASE CONNECTION ----------------

def connect_db():
    return sqlite3.connect(DB_NAME)


# ---------------- CREATE TABLE ----------------

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Employee (
            employee_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            salary REAL NOT NULL,
            joining_date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# ---------------- ADD EMPLOYEE ----------------

def add_employee():
    try:
        employee_id = int(input("Enter Employee ID: "))
        name = input("Enter Employee Name: ").strip()
        department = input("Enter Department: ").strip()
        salary = float(input("Enter Salary: "))
        joining_date = input("Enter Joining Date (YYYY-MM-DD): ")

        datetime.strptime(joining_date, "%Y-%m-%d")

        if not name or not department or salary < 0:
            print("Invalid employee details!")
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO Employee
            (employee_id, name, department, salary, joining_date)
            VALUES (?, ?, ?, ?, ?)
        """, (employee_id, name, department, salary, joining_date))

        conn.commit()
        conn.close()

        print("\nEmployee added successfully!")

    except ValueError:
        print("Please enter valid numeric values and date!")
    except sqlite3.IntegrityError:
        print("Employee ID already exists!")
    except sqlite3.Error as e:
        print("Database Error:", e)


# ---------------- SEARCH EMPLOYEE ----------------

def search_employee():
    name = input("Enter employee name to search: ").strip()

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM Employee
        WHERE name LIKE ?
    """, ('%' + name + '%',))

    employees = cursor.fetchall()
    conn.close()

    if employees:
        print("\nEmployee Found:")
        for emp in employees:
            print(emp)
    else:
        print("Employee not found!")


# ---------------- UPDATE SALARY ----------------

def update_salary():
    try:
        employee_id = int(input("Enter Employee ID: "))
        new_salary = float(input("Enter New Salary: "))

        if new_salary < 0:
            print("Salary cannot be negative!")
            return

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE Employee
            SET salary = ?
            WHERE employee_id = ?
        """, (new_salary, employee_id))

        conn.commit()

        if cursor.rowcount > 0:
            print("Salary updated successfully!")
        else:
            print("Employee ID not found!")

        conn.close()

    except ValueError:
        print("Please enter valid numeric values!")


# ---------------- DELETE EMPLOYEE ----------------

def delete_employee():
    try:
        employee_id = int(input("Enter Employee ID to delete: "))

        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM Employee
            WHERE employee_id = ?
        """, (employee_id,))

        conn.commit()

        if cursor.rowcount > 0:
            print("Employee deleted successfully!")
        else:
            print("Employee not found!")

        conn.close()

    except ValueError:
        print("Enter a valid Employee ID!")


# ---------------- DISPLAY ALL EMPLOYEES ----------------

def list_employees():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Employee ORDER BY employee_id")

    employees = cursor.fetchall()
    conn.close()

    if employees:
        print("\n========== ALL EMPLOYEES ==========")

        for emp in employees:
            print(
                f"ID: {emp[0]} | Name: {emp[1]} | "
                f"Department: {emp[2]} | Salary: {emp[3]:,.2f} | "
                f"Joining Date: {emp[4]}"
            )
    else:
        print("No employee records found!")


# ---------------- EXPORT TO EXCEL ----------------

def export_to_excel():
    conn = connect_db()

    df = pd.read_sql_query(
        "SELECT * FROM Employee ORDER BY employee_id",
        conn
    )

    conn.close()

    if df.empty:
        print("No employee data available to export!")
        return

    df.to_excel("employees.xlsx", index=False)

    print("\nData exported successfully to employees.xlsx")


# ---------------- BONUS: DEPARTMENT-WISE AVERAGE ----------------

def department_average_salary():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT department, AVG(salary)
        FROM Employee
        GROUP BY department
    """)

    results = cursor.fetchall()
    conn.close()

    print("\n===== DEPARTMENT-WISE AVERAGE SALARY =====")

    if results:
        for department, average in results:
            print(f"{department}: Rs. {average:,.2f}")
    else:
        print("No employee records found!")


# ---------------- MAIN MENU ----------------

def main():

    create_table()

    while True:

        print("\n===================================")
        print("    EMPLOYEE DATABASE SYSTEM")
        print("===================================")

        print("1. Add Employee")
        print("2. Search Employee by Name")
        print("3. Update Employee Salary")
        print("4. Delete Employee")
        print("5. List All Employees")
        print("6. Export to Excel")
        print("7. Department-wise Average Salary")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ")

        if choice == "1":
            add_employee()

        elif choice == "2":
            search_employee()

        elif choice == "3":
            update_salary()

        elif choice == "4":
            delete_employee()

        elif choice == "5":
            list_employees()

        elif choice == "6":
            export_to_excel()

        elif choice == "7":
            department_average_salary()

        elif choice == "8":
            print("Thank you for using Employee Database System!")
            break

        else:
            print("Invalid choice! Please select 1-8.")


# ---------------- RUN PROGRAM ----------------

if __name__ == "__main__":
    main()
