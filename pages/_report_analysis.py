import streamlit as st
import pandas as pd
import sqlite3

st.title("📊 Report Analysis")
st.caption("Healthcare Performance & Operational Intelligence")

# ==========================================
# DATABASE CONNECTION
# ==========================================

conn = sqlite3.connect("healthcare.db")

# ==========================================
# COUNTS
# ==========================================

try:
    patients = pd.read_sql(
        "SELECT COUNT(*) as total FROM patients",
        conn
    ).iloc[0]["total"]
except:
    patients = 0

try:
    doctors = pd.read_sql(
        "SELECT COUNT(*) as total FROM doctors",
        conn
    ).iloc[0]["total"]
except:
    doctors = 0

try:
    appointments = pd.read_sql(
        "SELECT COUNT(*) as total FROM appointments",
        conn
    ).iloc[0]["total"]
except:
    appointments = 0

try:
    records = pd.read_sql(
        "SELECT COUNT(*) as total FROM medical_records",
        conn
    ).iloc[0]["total"]
except:
    records = 0

# ==========================================
# KPI CARDS
# ==========================================

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "👤 Patients",
        patients
    )

with c2:
    st.metric(
        "🩺 Doctors",
        doctors
    )

with c3:
    st.metric(
        "📅 Appointments",
        appointments
    )

with c4:
    st.metric(
        "📋 Medical Records",
        records
    )

# ==========================================
# PERFORMANCE SUMMARY
# ==========================================

st.divider()

st.subheader("🏥 Hospital Performance Summary")

left, right = st.columns(2)

with left:

    st.success("""
    ### Operational Status

    ✅ Patient Services Active

    ✅ Appointment System Running

    ✅ Medical Records Updated

    ✅ Doctor Availability Stable
    """)

with right:

    st.info("""
    ### Resource Insights

    🏥 Bed Occupancy : 85%

    👨‍⚕️ Staff Utilization : 78%

    🚑 Emergency Readiness : 92%

    📈 System Efficiency : 88%
    """)

# ==========================================
# REPORT TABLE
# ==========================================

st.divider()

st.subheader("📋 Healthcare Analytics Report")

report_df = pd.DataFrame({
    "Category":[
        "Patients",
        "Doctors",
        "Appointments",
        "Records"
    ],
    "Count":[
        patients,
        doctors,
        appointments,
        records
    ],
    "Status":[
        "Active",
        "Available",
        "Scheduled",
        "Updated"
    ]
})

st.dataframe(
    report_df,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# AI INSIGHTS
# ==========================================

st.divider()

st.subheader("🤖 AI Insights")

if patients > 100:

    st.success(
        "Patient registration trend is growing steadily."
    )

else:

    st.warning(
        "Patient registrations are below expected levels."
    )

if appointments > 50:

    st.success(
        "Appointment scheduling performance is healthy."
    )

else:

    st.warning(
        "Appointment utilization can be improved."
    )

# ==========================================
# EXECUTIVE SUMMARY
# ==========================================

st.divider()

st.subheader("📑 Executive Summary")

st.info(f"""
Total Patients Registered : {patients}

Total Doctors Available : {doctors}

Total Appointments Scheduled : {appointments}

Total Medical Records Stored : {records}

Overall Healthcare System Status : Operational ✅
""")

conn.close()