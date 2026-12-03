import random
from pathlib import Path

import streamlit as st


EMPLOYEE_FILE = Path(__file__).resolve().with_name("employees.txt")


def get_employee_numbers():
    with EMPLOYEE_FILE.open("r", encoding="utf-8") as employee_file:
        return {
            line.strip() for line in employee_file if line.strip()
        }


def register_employee(name):
    if not name.strip():
        raise ValueError("Enter an employee name.")

    try:
        employee_numbers = get_employee_numbers()
    except FileNotFoundError:
        employee_numbers = set()

    available_numbers = [
        f"190{number:04d}"
        for number in range(1000, 10000)
        if f"190{number:04d}" not in employee_numbers
    ]
    if not available_numbers:
        raise RuntimeError("No employee numbers are available.")

    employee_number = random.choice(available_numbers)
    with EMPLOYEE_FILE.open("a", encoding="utf-8") as employee_file:
        employee_file.write(f"{employee_number}\n")
    return employee_number


def render_employee_management():
    st.subheader("Register an employee")
    with st.form("employee_registration_form", clear_on_submit=True):
        employee_name = st.text_input("Employee name")
        submitted = st.form_submit_button("Register employee")

    if submitted:
        if not employee_name.strip():
            st.error("Enter an employee name.")
        else:
            try:
                employee_number = register_employee(employee_name)
            except (OSError, RuntimeError) as error:
                st.error(f"Could not register the employee: {error}")
            else:
                st.success(
                    f"{employee_name.strip()}'s employee number is {employee_number}."
                )

    st.subheader("Registered employee numbers")
    try:
        employee_numbers = sorted(get_employee_numbers())
    except OSError as error:
        st.error(f"Could not read employee numbers: {error}")
    else:
        if employee_numbers:
            st.write(", ".join(employee_numbers))
        else:
            st.info("No employee numbers are registered yet.")
