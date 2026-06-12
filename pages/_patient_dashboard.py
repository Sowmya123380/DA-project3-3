import streamlit as st
import sqlite3
import pandas as pd

st.title("📋 Patient Dashboard")

conn = sqlite3.connect("healthcare.db")

st.subheader("Available Doctors")

doctors = pd.read_sql("""
SELECT
name,
specialization,
timing
FROM doctors
WHERE availability='Available'
""", conn)

st.dataframe(
    doctors,
    use_container_width=True
)

st.divider()

st.subheader("Appointments")

appointments = pd.read_sql("""
SELECT
p.name as Patient,
d.name as Doctor,
a.appointment_date,
a.status
FROM appointments a
JOIN patients p
ON a.patient_id=p.patient_id
JOIN doctors d
ON a.doctor_id=d.doctor_id
ORDER BY appointment_date DESC
""", conn)

st.dataframe(
    appointments,
    use_container_width=True
)

conn.close()