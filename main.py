import os

from dotenv import load_dotenv
from fastapi import FastAPI
from psycopg import connect
from pydantic import BaseModel


load_dotenv()

app = FastAPI(
    title="Employee Management API",
    description="API for managing employees",
    version="1.0.0"
)

DATABASE_URL = os.getenv("DATABASE_URL")

class Employee(BaseModel):
    emp_id: int
    emp_name: str
    emp_position: str
    emp_salary: float

@app.post("/employees")
def create_employee(employee: Employee):
    with connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO employees (emp_id, emp_name, emp_position, emp_salary)
                VALUES (%s, %s, %s, %s)
                """,
                (employee.emp_id, employee.emp_name, employee.emp_position, employee.emp_salary)
            )
    return {"message": "Employee created successfully"}

@app.get("/employees")
def get_employees():
    with connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT emp_id, emp_name, emp_position, emp_salary
                FROM employees
                """
            )
            employees = cur.fetchall()
    return {"employees": [
        {"emp_id": emp[0], "emp_name": emp[1], "emp_position": emp[2], "emp_salary": emp[3]}
        for emp in employees
    ]}

@app.put("/employees/{emp_id}")
def update_employee(emp_id: int, employee: Employee):
    with connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                UPDATE employees
                SET emp_name = %s, emp_position = %s, emp_salary = %s
                WHERE emp_id = %s
                """,
                (employee.emp_name, employee.emp_position, employee.emp_salary, emp_id)
            )
    return {"message": "Employee updated successfully"}

@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int):
    with connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                DELETE FROM employees
                WHERE emp_id = %s
                """,
                (emp_id,)
            )
    return {"message": "Employee deleted successfully"}

# partial update for employee salary
@app.patch("/employees/{emp_id}/salary")
def update_employee_salary(emp_id: int, emp_salary: float):
    with connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                UPDATE employees
                SET emp_salary = %s
                WHERE emp_id = %s
                """,
                (emp_salary, emp_id)
            )
    return {"message": "Employee salary updated successfully"}