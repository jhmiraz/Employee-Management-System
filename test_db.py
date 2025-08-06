# check_data.py
import mysql.connector
try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="araf4444",
        database="employee_db"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT e.id, e.name, d.name, r.name, sh.salary, e.join_date "
                   "FROM employees e "
                   "JOIN departments d ON e.department_id = d.id "
                   "JOIN roles r ON e.role_id = r.id "
                   "LEFT JOIN salary_history sh ON e.id = sh.employee_id "
                   "WHERE sh.to_date IS NULL OR sh.to_date >= CURDATE()")
    print("Employees:", cursor.fetchall())
    conn.close()
except mysql.connector.Error as err:
    print(f"Error: {err}")