"""
USE CASE: API Interaction with PostgreSQL using Python.
TASK: Learning how to perform database initialization, data insertion, 
      and complex filtering using parameterized queries.
"""

import psycopg2
import json

# Database connection parameters - Update these based on your local setup
DB_PARAMS = {
    "host": "localhost",
    "database": "postgres",
    "user": "postgres",
    "password": "your_password_here",
    "port": "5432"
}

def get_connection():
    return psycopg2.connect(**DB_PARAMS)

def initialize_database():
    """Initializes the database schema using an external SQL file."""
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                with open('../../sql/init_schema.sql', 'r') as f:
                    cur.execute(f.read())
                conn.commit()
                print("[+] Database initialized.")
    except Exception as e:
        print(f"[!] Init error: {e}")

def add_employee(name, dept, title, salary, skills_dict):
    """Demonstrates inserting data with JSONB support."""
    query = """
        INSERT INTO employees (name, department, job_title, salary, skills)
        VALUES (%s, %s, %s, %s, %s);
    """
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, (name, dept, title, salary, json.dumps(skills_dict)))
                conn.commit()
                print(f"[+] Record added for: {name}")
    except Exception as e:
        print(f"[!] Insert error: {e}")

def filter_data(min_salary, dept=None):
    """Demonstrates data selection based on specific criteria."""
    query = "SELECT name, job_title, salary FROM employees WHERE salary >= %s"
    params = [min_salary]
    
    if dept:
        query += " AND department = %s"
        params.append(dept)
        
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query, tuple(params))
                for name, title, sal in cur.fetchall():
                    print(f"Result: {name} | {title} | ${sal}")
    except Exception as e:
        print(f"[!] Query error: {e}")

if __name__ == "__main__":
    initialize_database()
    add_employee("John Doe", "IT", "Data Engineer", 88000, {"SQL": 5, "API": 4})
    filter_data(80000, dept="IT")