import streamlit as st
import sqlite3

st.title("🔐 Healthcare Login")

role = st.selectbox(
    "Login As",
    [
        "Admin",
        "Doctor",
        "Patient"
    ]
)

username = st.text_input(
    "Username"
)

password = st.text_input(
    "Password",
    type="password"
)

if st.button("Login"):

    conn = sqlite3.connect(
        "healthcare.db"
    )

    cursor = conn.cursor()

    # =====================
    # ADMIN LOGIN
    # =====================

    if role == "Admin":

        cursor.execute("""
        SELECT *
        FROM admin
        WHERE username = ?
        AND password = ?
        """,
        (
            username,
            password
        ))

        user = cursor.fetchone()

    # =====================
    # DOCTOR LOGIN
    # =====================

    elif role == "Doctor":

        cursor.execute("""
        SELECT *
        FROM doctors
        WHERE username = ?
        AND password = ?
        """,
        (
            username,
            password
        ))

        user = cursor.fetchone()

    # =====================
    # PATIENT LOGIN
    # =====================

    else:

        cursor.execute("""
        SELECT *
        FROM patients
        WHERE username = ?
        AND password = ?
        """,
        (
            username,
            password
        ))

        user = cursor.fetchone()

    conn.close()

    if user:

        st.session_state["logged_in"] = True
        st.session_state["role"] = role

        st.success(
            f"{role} Login Successful ✅"
        )

    else:

        st.error(
            "Invalid Username or Password ❌"
        )

# =====================
# LOGOUT
# =====================

if st.session_state.get("logged_in"):

    st.success(
        f"Current Role: {st.session_state['role']}"
    )

    if st.button("Logout"):

        st.session_state.clear()

        st.rerun()