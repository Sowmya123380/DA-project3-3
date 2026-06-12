import streamlit as st
import sqlite3

st.title("👥 User Registration")

role = st.selectbox(
    "Register As",
    ["Patient", "Doctor"]
)

if role == "Patient":

    with st.form("patient_form"):

        name = st.text_input("Full Name")

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=120
        )

        gender = st.selectbox(
            "Gender",
            ["Male", "Female", "Other"]
        )

        blood_group = st.selectbox(
            "Blood Group",
            ["A+","A-","B+","B-","AB+","AB-","O+","O-"]
        )

        username = st.text_input(
            "Username"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        submit = st.form_submit_button(
            "Register Patient"
        )

    if submit:

        conn = sqlite3.connect(
            "healthcare.db"
        )

        conn.execute("""
        INSERT INTO patients
        (
            name,
            age,
            gender,
            blood_group,
            username,
            password
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            name,
            age,
            gender,
            blood_group,
            username,
            password
        ))

        conn.commit()
        conn.close()

        st.success(
            "Patient Registered Successfully ✅"
        )

else:

    with st.form("doctor_form"):

        name = st.text_input(
            "Doctor Name"
        )

        specialization = st.selectbox(
            "Specialization",
            [
                "General Physician",
                "Cardiologist",
                "Neurologist",
                "Dermatologist",
                "Orthopedic",
                "Pediatrician"
            ]
        )

        experience = st.number_input(
            "Experience (Years)",
            min_value=0,
            max_value=50
        )

        username = st.text_input(
            "Username"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        submit = st.form_submit_button(
            "Register Doctor"
        )

    if submit:

        conn = sqlite3.connect(
            "healthcare.db"
        )

        conn.execute("""
        INSERT INTO doctors
        (
            name,
            specialization,
            experience,
            username,
            password
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            name,
            specialization,
            experience,
            username,
            password
        ))

        conn.commit()
        conn.close()

        st.success(
            "Doctor Registered Successfully ✅"
        )