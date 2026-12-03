import sqlite3

DB_NAME = "employees.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


def create_table():
    with connect_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                role TEXT NOT NULL,
                salary REAL NOT NULL
            )
        """)


def add_employee():
    print("\\n--- Add Employee ---")
    name = input("Employee name: ").strip()
    role = input("Job role: ").strip()

    try:
        salary = float(input("Salary: "))
        if not name or not role or salary < 0:
            print("Please enter valid details. Salary cannot be negative.")
            return
    except ValueError:
        print("Salary must be a number.")
        return

    with connect_db() as conn:
        conn.execute(
            "INSERT INTO employees (name, role, salary) VALUES (?, ?, ?)",
            (name, role, salary)
        )
    print("Employee added successfully!")


def view_employees():
    print("\\n--- Employee List ---")
    with connect_db() as conn:
        rows = conn.execute(
            "SELECT id, name, role, salary FROM employees ORDER BY id"
        ).fetchall()

    if not rows:
        print("No employees found.")
        return

    print(f"{'ID':<5}{'NAME':<22}{'ROLE':<20}{'SALARY':>12}")
    print("-" * 59)
    for emp_id, name, role, salary in rows:
        print(f"{emp_id:<5}{name:<22}{role:<20}{salary:>12.2f}")


def search_employee():
    print("\\n--- Search Employee ---")
    name = input("Enter full or partial name: ").strip()
    with connect_db() as conn:
        rows = conn.execute(
            "SELECT id, name, role, salary FROM employees WHERE name LIKE ?",
            (f"%{name}%",)
        ).fetchall()

    if rows:
        for emp_id, emp_name, role, salary in rows:
            print(f"ID: {emp_id} | Name: {emp_name} | Role: {role} | Salary: {salary:.2f}")
    else:
        print("No matching employee found.")


def update_salary():
    print("\\n--- Update Salary ---")
    try:
        emp_id = int(input("Employee ID: "))
        new_salary = float(input("New salary: "))
        if new_salary < 0:
            print("Salary cannot be negative.")
            return
    except ValueError:
        print("Enter a valid ID and salary.")
        return

    with connect_db() as conn:
        cursor = conn.execute(
            "UPDATE employees SET salary = ? WHERE id = ?",
            (new_salary, emp_id)
        )

    if cursor.rowcount:
        print("Salary updated successfully!")
    else:
        print("Employee ID not found.")


def delete_employee():
    print("\\n--- Delete Employee ---")
    try:
        emp_id = int(input("Employee ID to delete: "))
    except ValueError:
        print("Employee ID must be a number.")
        return

    confirm = input("Are you sure? (y/n): ").strip().lower()
    if confirm != "y":
        print("Delete cancelled.")
        return

    with connect_db() as conn:
        cursor = conn.execute(
            "DELETE FROM employees WHERE id = ?",
            (emp_id,)
        )

    if cursor.rowcount:
        print("Employee deleted successfully!")
    else:
        print("Employee ID not found.")


def main():
    create_table()

    while True:
        print("\\n====== EMPLOYEE MANAGEMENT SYSTEM ======")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Salary")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            update_salary()
        elif choice == "5":
            delete_employee()
        elif choice == "6":
            print("Thank you for using Employee Management System!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
