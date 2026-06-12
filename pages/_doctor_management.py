import streamlit as st
import sqlite3
import pandas as pd

st.title("👨‍⚕️ Doctor Management System")
st.caption("Manage Hospital Doctors & Specialists")

# ==========================================
# DATABASE
# ==========================================

conn = sqlite3.connect("healthcare.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS doctors(
    doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    specialization TEXT,
    experience INTEGER
)
""")

conn.commit()

# ==========================================
# ADD DOCTOR
# ==========================================

st.subheader("➕ Add New Doctor")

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
            "Pediatrician",
            "ENT Specialist",
            "Oncologist"
        ]
    )

    experience = st.number_input(
        "Experience (Years)",
        min_value=0,
        max_value=50
    )

    submit = st.form_submit_button(
        "Add Doctor"
    )

if submit:

    conn.execute(
        """
        INSERT INTO doctors
        (
            name,
            specialization,
            experience
        )
        VALUES (?, ?, ?)
        """,
        (
            name,
            specialization,
            experience
        )
    )

    conn.commit()

    st.success(
        f"✅ Dr. {name} Added Successfully"
    )

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_sql(
    "SELECT * FROM doctors",
    conn
)

# ==========================================
# DASHBOARD
# ==========================================

st.divider()

st.subheader("📊 Doctor Dashboard")

total_doctors = len(df)

specializations = (
    df["specialization"].nunique()
    if len(df) > 0 else 0
)

avg_exp = (
    round(df["experience"].mean(), 1)
    if len(df) > 0 else 0
)

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "👨‍⚕️ Total Doctors",
        total_doctors
    )

with c2:
    st.metric(
        "🩺 Specializations",
        specializations
    )

with c3:
    st.metric(
        "⭐ Avg Experience",
        avg_exp
    )

# ==========================================
# SEARCH
# ==========================================

st.divider()

st.subheader("🔍 Search Doctor")

search = st.text_input(
    "Search by Name"
)

if search:

    filtered_df = df[
        df["name"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

else:
    filtered_df = df

# ==========================================
# DOCTOR LIST
# ==========================================

st.divider()

st.subheader("📋 Doctor Directory")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# DELETE DOCTOR
# ==========================================

if len(df) > 0:

    st.divider()

    st.subheader("🗑 Remove Doctor")

    doctor_id = st.selectbox(
        "Select Doctor ID",
        df["doctor_id"]
    )

    if st.button(
        "Delete Doctor"
    ):

        conn.execute(
            """
            DELETE FROM doctors
            WHERE doctor_id = ?
            """,
            (int(doctor_id),)
        )

        conn.commit()

        st.success(
            "Doctor Removed Successfully ✅"
        )

# ==========================================
# SPECIALIZATION SUMMARY
# ==========================================

st.divider()

st.subheader("🏥 Specialization Summary")

if len(df) > 0:

    summary = (
        df["specialization"]
        .value_counts()
        .reset_index()
    )

    summary.columns = [
        "Specialization",
        "Doctors"
    ]

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "No doctors available."
    )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.success(
    f"""
    Hospital Doctor Network

    Total Doctors: {total_doctors}

    Active Specializations: {specializations}

    Average Experience: {avg_exp} Years
    """
)

conn.close()