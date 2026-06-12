import streamlit as st
import pandas as pd
import sqlite3

st.title("🏥 HealthAI Command Center")
st.caption("AI-Powered Healthcare Prediction & Resource Management System")

# ==========================================
# KPI METRICS
# ==========================================

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.metric("👨‍⚕️ Patients", "420", "+12")

with m2:
    st.metric("🩺 Doctors", "58", "+5")

with m3:
    st.metric("📅 Appointments", "184", "+22")

with m4:
    st.metric("📋 EHR Records", "1,248", "+35")

st.divider()

# ==========================================
# HOSPITAL OPERATIONS
# ==========================================

st.subheader("🚨 Hospital Operations Center")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.info("""
    **🏥 Bed Status**

    Available: 48

    Occupied: 112

    ICU Available: 8
    """)

with c2:
    st.success("""
    **👨‍⚕️ Staff Status**

    Doctors On Duty: 24

    Nurses Active: 56

    Specialists: 12
    """)

with c3:
    st.warning("""
    **📅 Today's Schedule**

    Appointments: 42

    Walk-ins: 16

    Surgeries: 5
    """)

with c4:
    st.error("""
    **🚨 Emergency Unit**

    Critical Cases: 3

    Ambulances Active: 2

    ER Occupancy: 78%
    """)

st.divider()

# ==========================================
# LIVE ACTIVITY
# ==========================================

st.subheader("📢 Live Activity Feed")

activity = pd.DataFrame({
    "Time":[
        "10:15 AM",
        "10:08 AM",
        "09:55 AM",
        "09:42 AM",
        "09:20 AM"
    ],
    "Activity":[
        "Patient Registered",
        "Appointment Scheduled",
        "Prescription Generated",
        "Doctor Added",
        "Medical Record Updated"
    ],
    "Status":[
        "Completed",
        "Completed",
        "Completed",
        "Completed",
        "Completed"
    ]
})

st.dataframe(
    activity,
    use_container_width=True,
    hide_index=True
)

st.divider()

# ==========================================
# QUICK ACTIONS
# ==========================================

st.subheader("⚡ Quick Actions")

q1, q2, q3, q4 = st.columns(4)

with q1:
    st.button("➕ Register Patient")

with q2:
    st.button("📅 Schedule Appointment")

with q3:
    st.button("📋 Create EHR")

with q4:
    st.button("💊 Generate Prescription")

st.divider()

# ==========================================
# AI SERVICES
# ==========================================

st.subheader("🤖 AI Services Status")

a1, a2, a3, a4 = st.columns(4)

with a1:
    st.success("Disease Prediction\n\n🟢 Online")

with a2:
    st.success("Treatment Recommendation\n\n🟢 Online")

with a3:
    st.success("Outcome Prediction\n\n🟢 Online")

with a4:
    st.success("Resource Allocation\n\n🟢 Online")

st.divider()

st.caption("HealthAI • Professional Hospital Management Platform")