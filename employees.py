from pathlib import Path

import streamlit as st


EMPLOYEE_FILE = Path(__file__).resolve().with_name("employees.txt")
ADMIN_ACCESS_CODE = "1905749"


def get_employee_numbers():
    with EMPLOYEE_FILE.open("r", encoding="utf-8") as employee_file:
        employee_numbers = set()
        for line in employee_file:
            employee_number = line.strip()
            if employee_number:
                employee_numbers.add(employee_number)
        return employee_numbers


def register_employee(employee_number):
    employee_number = employee_number.strip()
    if (
        len(employee_number) != 7
        or not employee_number.startswith("190")
        or not employee_number[3:].isdigit()
    ):
        raise ValueError("Employee numbers must be 7 digits and start with 190.")
    try:
        employee_numbers = get_employee_numbers()
    except FileNotFoundError:
        employee_numbers = set()

    if employee_number in employee_numbers:
        raise ValueError("That employee number is already registered.")

    with EMPLOYEE_FILE.open("a", encoding="utf-8") as employee_file:
        employee_file.write(f"{employee_number}\n")
    return employee_number


def render_employee_management():
    st.subheader("Add an employee number")
    registration_notice = st.session_state.pop(
        "employee_registration_notice", None
    )
    if registration_notice:
        st.success(registration_notice)

    with st.form("employee_registration_form", clear_on_submit=True):
        employee_number = st.text_input(
            "Employee number",
            key="employee_registration_number",
            help="Enter a 7-digit number beginning with 190, such as 1903456.",
        )
        access_code = st.text_input(
            "Admin access code",
            type="password",
            key="employee_admin_access_code",
        )
        submitted = st.form_submit_button(
            "Register employee", key="register_employee_button"
        )

    if submitted:
        if access_code != ADMIN_ACCESS_CODE:
            st.error("Invalid admin access code.")
        else:
            try:
                registered_number = register_employee(employee_number)
            except (OSError, ValueError) as error:
                st.error(f"Could not register the employee number: {error}")
            else:
                st.session_state["employee_registration_notice"] = (
                    f"Employee number {registered_number} added."
                )
                st.rerun()
