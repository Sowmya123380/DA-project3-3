import streamlit as st
import sqlite3
import pandas as pd

st.title("👨‍⚕️ Doctor Dashboard")

conn = sqlite3.connect("healthcare.db")

st.subheader("Availability")

doctor_name = st.text_input(
    "Doctor Name"
)

availability = st.selectbox(
    "Status",
    [
        "Available",
        "Unavailable"
    ]
)

timing = st.text_input(
    "Available Timing",
    placeholder="9 AM - 5 PM"
)

if st.button("Update Availability"):

    conn.execute("""
    UPDATE doctors
    SET availability=?,
        timing=?
    WHERE name=?
    """,
    (
        availability,
        timing,
        doctor_name
    ))

    conn.commit()

    st.success(
        "Availability Updated ✅"
    )

st.divider()

st.subheader("Today's Appointments")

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