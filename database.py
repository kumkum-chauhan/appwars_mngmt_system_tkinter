import sqlite3
import os

# Get the directory where the script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "appware_management.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            emp_id TEXT PRIMARY KEY,
            emp_name TEXT NOT NULL,
            emp_number TEXT NOT NULL,
            emp_designation TEXT NOT NULL,
            joining_date TEXT NOT NULL,
            emp_sal TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def add_employee(emp_id, emp_name, emp_number, emp_designation, joining_date, emp_sal):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO employees VALUES (?, ?, ?, ?, ?, ?)", 
                       (emp_id, emp_name, emp_number, emp_designation, joining_date, emp_sal))
        conn.commit()
        return True, "Employee added successfully"
    except sqlite3.IntegrityError:
        return False, "Employee ID already exists"
    finally:
        conn.close()

def fetch_employees():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()
    conn.close()
    return rows

def update_employee(emp_id, emp_name, emp_number, emp_designation, joining_date, emp_sal):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE employees 
        SET emp_name=?, emp_number=?, emp_designation=?, joining_date=?, emp_sal=? 
        WHERE emp_id=?
    """, (emp_name, emp_number, emp_designation, joining_date, emp_sal, emp_id))
    conn.commit()
    conn.close()
    return True, "Employee updated successfully"

def delete_employee(emp_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM employees WHERE emp_id=?", (emp_id,))
    conn.commit()
    conn.close()
    return True, "Employee deleted successfully"

def search_employee(search_by, search_text):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    query = f"SELECT * FROM employees WHERE {search_by} LIKE ?"
    cursor.execute(query, ('%' + search_text + '%',))
    rows = cursor.fetchall()
    conn.close()
    return rows
