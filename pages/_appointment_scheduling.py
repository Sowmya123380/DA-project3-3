import streamlit as st
import sqlite3
import pandas as pd
from datetime import date

st.title("📅 Book Appointment")

conn = sqlite3.connect("healthcare.db")

patients = pd.read_sql(
    "SELECT * FROM patients",
    conn
)

doctors = pd.read_sql("""
SELECT *
FROM doctors
WHERE availability='Available'
""", conn)

patient_name = st.selectbox(
    "Select Patient",
    patients["name"]
)

doctor_name = st.selectbox(
    "Available Doctors",
    doctors["name"]
)

appointment_date = st.date_input(
    "Appointment Date",
    date.today()
)

if st.button("Book Appointment"):

    patient_id = patients[
        patients["name"] == patient_name
    ]["patient_id"].values[0]

    doctor_id = doctors[
        doctors["name"] == doctor_name
    ]["doctor_id"].values[0]

    conn.execute("""
    INSERT INTO appointments
    (
        patient_id,
        doctor_id,
        appointment_date,
        status
    )
    VALUES (?, ?, ?, ?)
    """,
    (
        int(patient_id),
        int(doctor_id),
        str(appointment_date),
        "Booked"
    ))

    conn.commit()

    st.success(
        "Appointment Booked Successfully ✅"
    )

conn.close()