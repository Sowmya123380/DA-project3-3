import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime

st.title("🚨 Emergency Alert Center")
st.caption("Real-Time Emergency Monitoring & Incident Management")

# ==========================================
# DATABASE
# ==========================================

conn = sqlite3.connect("healthcare.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS emergency_alerts(
    alert_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT,
    alert_type TEXT,
    severity TEXT,
    location TEXT,
    status TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()

# ==========================================
# CREATE ALERT
# ==========================================

st.subheader("🚑 Create Emergency Alert")

with st.form("alert_form"):

    patient_name = st.text_input(
        "Patient Name"
    )

    alert_type = st.selectbox(
        "Emergency Type",
        [
            "Cardiac Arrest",
            "Respiratory Failure",
            "Stroke",
            "Trauma",
            "Critical Injury",
            "ICU Emergency",
            "Accident Case",
            "Other"
        ]
    )

    severity = st.selectbox(
        "Severity Level",
        [
            "Low",
            "Medium",
            "High",
            "Critical"
        ]
    )

    location = st.text_input(
        "Ward / Location"
    )

    submit = st.form_submit_button(
        "Generate Alert"
    )

if submit:

    conn.execute(
        """
        INSERT INTO emergency_alerts
        (
            patient_name,
            alert_type,
            severity,
            location,
            status
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            patient_name,
            alert_type,
            severity,
            location,
            "Active"
        )
    )

    conn.commit()

    st.success(
        "🚨 Emergency Alert Generated Successfully"
    )

# ==========================================
# LOAD ALERTS
# ==========================================

alerts = pd.read_sql(
    """
    SELECT *
    FROM emergency_alerts
    ORDER BY created_at DESC
    """,
    conn
)

# ==========================================
# DASHBOARD
# ==========================================

st.divider()

st.subheader("📊 Emergency Overview")

total_alerts = len(alerts)

active_alerts = len(
    alerts[alerts["status"] == "Active"]
)

critical_alerts = len(
    alerts[alerts["severity"] == "Critical"]
)

resolved_alerts = len(
    alerts[alerts["status"] == "Resolved"]
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "🚨 Total Alerts",
        total_alerts
    )

with c2:
    st.metric(
        "🔴 Active",
        active_alerts
    )

with c3:
    st.metric(
        "⚠ Critical",
        critical_alerts
    )

with c4:
    st.metric(
        "✅ Resolved",
        resolved_alerts
    )

# ==========================================
# LIVE ALERTS
# ==========================================

st.divider()

st.subheader("🚨 Live Emergency Alerts")

if len(alerts) > 0:

    for _, row in alerts.iterrows():

        if row["severity"] == "Critical":

            st.error(
                f"""
                🚨 CRITICAL ALERT

                Patient: {row['patient_name']}

                Emergency: {row['alert_type']}

                Location: {row['location']}

                Status: {row['status']}
                """
            )

        elif row["severity"] == "High":

            st.warning(
                f"""
                HIGH PRIORITY

                Patient: {row['patient_name']}

                Emergency: {row['alert_type']}

                Location: {row['location']}
                """
            )

        else:

            st.info(
                f"""
                {row['patient_name']} |
                {row['alert_type']} |
                {row['location']}
                """
            )

else:

    st.success(
        "No active emergencies."
    )

# ==========================================
# ALERT TABLE
# ==========================================

st.divider()

st.subheader("📋 Emergency Log")

st.dataframe(
    alerts,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# RESOLVE ALERT
# ==========================================

if len(alerts) > 0:

    st.divider()

    st.subheader("✅ Resolve Alert")

    selected_alert = st.selectbox(
        "Select Alert ID",
        alerts["alert_id"]
    )

    if st.button(
        "Mark as Resolved"
    ):

        conn.execute(
            """
            UPDATE emergency_alerts
            SET status='Resolved'
            WHERE alert_id=?
            """,
            (int(selected_alert),)
        )

        conn.commit()

        st.success(
            "Alert Resolved Successfully"
        )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.info(
    f"""
    Emergency Monitoring Center

    Total Alerts: {total_alerts}

    Active Cases: {active_alerts}

    Critical Cases: {critical_alerts}
    """
)

conn.close()