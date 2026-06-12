import streamlit as st
import sqlite3
import pandas as pd

st.title("📋 Appointment Records")

conn = sqlite3.connect("healthcare.db")

query = """
SELECT
a.appointment_id,
p.name AS Patient,
d.name AS Doctor,
a.appointment_date,
a.status
FROM appointments a
JOIN patients p
ON a.patient_id = p.patient_id
JOIN doctors d
ON a.doctor_id = d.doctor_id
"""

df = pd.read_sql(query, conn)

st.dataframe(
    df,
    use_container_width=True
)

conn.close()