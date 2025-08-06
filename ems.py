import sys
import mysql.connector
from datetime import date
from tabulate import tabulate

# Set console encoding to UTF-8
sys.stdout.reconfigure(encoding='utf-8')

def connect_db():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="araf4444",
            database="employee_db"
        )
    except mysql.connector.Error as err:
        raise Exception(f"MySQL Error: {err}")


def get_or_create(cursor, table, name):
    query = f"SELECT id FROM {table} WHERE name = %s"
    cursor.execute(query, (name,))  
    result = cursor.fetchone()

    if result:
        return result[0]
    else:
        insert_query = f"INSERT INTO {table} (name) VALUES (%s)"
        cursor.execute(insert_query, (name,))  
        return cursor.lastrowid

    



def add_employee():
    try:
        name = input("Enter employee name: ").strip()
        dept_name = input("Enter department: ").strip()
        role_name = input("Enter role: ").strip()
        salary = float(input("Enter salary: "))
        join_date = date.today()

        db = connect_db()
        cursor = db.cursor()

        # Get or create department
        department_id = get_or_create(cursor, "departments", dept_name)

        # Get or create role
        role_id = get_or_create(cursor, "roles", role_name)

        # Insert into employees
        insert_emp = """
            INSERT INTO employees (name, department_id, role_id, join_date)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(insert_emp, (name, department_id, role_id, join_date))
        employee_id = cursor.lastrowid

        # Insert into salary_history
        insert_salary = """
            INSERT INTO salary_history (employee_id, salary, from_date)
            VALUES (%s, %s, %s)
        """
        cursor.execute(insert_salary, (employee_id, salary, join_date))

        db.commit()
        print("✅ Employee and salary added successfully.")
        db.close()

    except ValueError as ve:
        print("❌ Invalid input (e.g., salary must be a number):", ve)
    except Exception as e:
        print("❌ Error adding employee:", e)

def view_employees():
    try:
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM employees")
        result = cursor.fetchall()

        headers = ["ID", "Name", "Department", "Role", "Salary", "Join Date"]
        print(tabulate(result, headers=headers, tablefmt="grid"))

        db.close()
    except Exception as e:
        print("❌ Error viewing employees:", e)


def update_employee():
    try:
        emp_id=int(input("enter emp id: "))
        print("What do you want to update?")
        print("1. Name")
        print("2. Department")
        print("3. Role")
        print("4. Salary")
        choice = input("enter choice: ")

        field_map={
            "1": "name",
            "2": "department",
            "3": "role",
            "4": "salary"
        }

        if choice not in field_map:
            print("invalid input")
            return
        new_value = input(f"Enter new {field_map[choice]}: ")
        if choice == "4":
            new_value = float(new_value)

        db = connect_db()
        cursor=db.cursor()
        sql = f"update employee set{field_map[choice]} = %s WHERE Id=%s"
        cursor.execute(sql,(new_value, emp_id))
        db.close()

    except Exception as e:
        print("error updating employee: " , e)
        
# Test the database connection
try:
    db = connect_db()
    print("✅ Connected to MySQL database.")
    db.close()
except Exception as e:
    print("❌ Connection failed:", e)

def delete_employee():
    try:
        emp_id = int(input("Enter employee ID to delete: "))
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("DELETE FROM employees WHERE id = %s", (emp_id,))
        db.commit()
        print("✅ Employee deleted successfully.")
        db.close()
    except Exception as e:
        print("❌ Error deleting employee:", e)

def filter_by_department():
    try:
        dept = input("Enter department name to filter: ")
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM employees WHERE department = %s", (dept,))
        result = cursor.fetchall()

        if result:
            headers = ["ID", "Name", "Department", "Role", "Salary", "Join Date"]
            print(tabulate(result, headers=headers, tablefmt="grid"))
        else:
            print("⚠️ No employees found in this department.")

        db.close()
    except Exception as e:
        print("❌ Error filtering by department:", e)

def update_salary():
    try:
        emp_id= int(input("enter employee id: "))
        new_salary= float(input("enter new salary: "))
        today= date.today()

        db= connect_db()
        cursor= db.cursor()

        close_querry="""UPDATE salary_history set to_date = %s 
        where employee_id= % and to_date is NULL"""
        insert_query = """
            INSERT INTO salary_history (employee_id, salary, from_date)
            VALUES (%s, %s, %s)
        """

        cursor.execute(insert_query,(emp_id,new_salary,today))
        db.commit()
        print("salary updated with history tracked")

    except Exception as e:
        print("error updating salary:" ,e)



if __name__ == "__main__":
    while True:
        print("\nEmployee Management System")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Filter by Department")
        print("6. Update Salary")
        print("7. Exit")
        choice = input("Enter choice (1-7): ")  # Fixed typo: 'choise' to 'choice'
        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            update_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            filter_by_department()
        elif choice == "6":
            update_salary()
        elif choice == "7":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")
