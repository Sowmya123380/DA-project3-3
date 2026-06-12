import streamlit as st
import sqlite3
import pandas as pd
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet

# =====================================
# PAGE TITLE
# =====================================

st.title("🩺 Electronic Health Records")

conn = sqlite3.connect("healthcare.db")

# =====================================
# LOAD PATIENTS
# =====================================

patients = pd.read_sql(
    "SELECT patient_id, name FROM patients",
    conn
)

# =====================================
# ADD MEDICAL RECORD
# =====================================

st.subheader("➕ Add Medical Record")

if len(patients) == 0:

    st.warning("No patients available. Please register a patient first.")

else:

    patient_name = st.selectbox(
        "Select Patient",
        patients["name"]
    )

    doctor_name = st.text_input(
        "Doctor Name"
    )

    visit_date = st.date_input(
        "Visit Date"
    )

    diagnosis = st.text_area(
        "Diagnosis"
    )

    prescription = st.text_area(
        "Prescription"
    )

    notes = st.text_area(
        "Doctor Notes"
    )

    if st.button("💾 Save Record"):

        patient_id = patients[
            patients["name"] == patient_name
        ]["patient_id"].values[0]

        conn.execute(
            """
            INSERT INTO medical_records
            (
                patient_id,
                doctor_name,
                visit_date,
                diagnosis,
                prescription,
                notes
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                int(patient_id),
                doctor_name,
                str(visit_date),
                diagnosis,
                prescription,
                notes
            )
        )

        # Activity Log

        try:

            conn.execute(
                """
                INSERT INTO activity_logs(activity)
                VALUES ('Medical Record Created')
                """
            )

        except:
            pass

        conn.commit()

        st.success(
            "Medical Record Saved Successfully ✅"
        )

# =====================================
# VIEW MEDICAL HISTORY
# =====================================

st.divider()

st.subheader("📋 Medical History")

query = """
SELECT
m.record_id,
p.name AS Patient,
m.doctor_name,
m.visit_date,
m.diagnosis,
m.prescription,
m.notes,
m.created_at
FROM medical_records m
JOIN patients p
ON m.patient_id = p.patient_id
ORDER BY m.created_at DESC
"""

try:

    df = pd.read_sql(
        query,
        conn
    )

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

except Exception as e:

    st.error(
        "Database structure needs updating."
    )

    st.stop()

# =====================================
# DOWNLOAD PRESCRIPTION PDF
# =====================================

st.divider()

st.subheader("📄 Generate Prescription")

if len(df) > 0:

    selected_record = st.selectbox(
        "Select Record ID",
        df["record_id"]
    )

    if st.button("Generate Prescription PDF"):

        record = df[
            df["record_id"] == selected_record
        ].iloc[0]

        pdf_name = (
            f"Prescription_{selected_record}.pdf"
        )

        doc = SimpleDocTemplate(
            pdf_name
        )

        styles = getSampleStyleSheet()

        content = []

        # Hospital Header

        content.append(
            Paragraph(
                "HEALTHAI HOSPITAL",
                styles["Title"]
            )
        )

        content.append(
            Paragraph(
                "Official Medical Prescription",
                styles["Heading2"]
            )
        )

        content.append(
            Spacer(1, 15)
        )

        content.append(
            Paragraph(
                f"<b>Patient Name:</b> {record['Patient']}",
                styles["Normal"]
            )
        )

        content.append(
            Paragraph(
                f"<b>Doctor Name:</b> {record['doctor_name']}",
                styles["Normal"]
            )
        )

        content.append(
            Paragraph(
                f"<b>Visit Date:</b> {record['visit_date']}",
                styles["Normal"]
            )
        )

        content.append(
            Spacer(1, 10)
        )

        content.append(
            Paragraph(
                f"<b>Diagnosis:</b> {record['diagnosis']}",
                styles["Normal"]
            )
        )

        content.append(
            Spacer(1, 10)
        )

        content.append(
            Paragraph(
                f"<b>Prescription:</b> {record['prescription']}",
                styles["Normal"]
            )
        )

        content.append(
            Spacer(1, 10)
        )

        content.append(
            Paragraph(
                f"<b>Doctor Notes:</b> {record['notes']}",
                styles["Normal"]
            )
        )

        content.append(
            Spacer(1, 30)
        )

        content.append(
            Paragraph(
                "Doctor Signature: _______________________",
                styles["Normal"]
            )
        )

        doc.build(content)

        try:

            conn.execute(
                """
                INSERT INTO activity_logs(activity)
                VALUES ('Prescription Generated')
                """
            )

            conn.commit()

        except:
            pass

        with open(pdf_name, "rb") as file:

            st.download_button(
                label="⬇ Download Prescription PDF",
                data=file,
                file_name=pdf_name,
                mime="application/pdf"
            )

else:

    st.info(
        "No medical records available."
    )

# =====================================
# CLOSE DATABASE
# =====================================

conn.close()