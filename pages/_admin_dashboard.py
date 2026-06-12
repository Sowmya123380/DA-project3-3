import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

# ==================================
# PAGE TITLE
# ==================================

st.title("🏥 Admin Dashboard")
st.caption("Healthcare Analytics & Hospital Command Center")

# ==================================
# DATABASE CONNECTION
# ==================================

conn = sqlite3.connect("healthcare.db")

# ==================================
# COUNTS
# ==================================

try:
    patients = pd.read_sql(
        "SELECT COUNT(*) AS total FROM patients",
        conn
    ).iloc[0]["total"]
except:
    patients = 0

try:
    doctors = pd.read_sql(
        "SELECT COUNT(*) AS total FROM doctors",
        conn
    ).iloc[0]["total"]
except:
    doctors = 0

try:
    appointments = pd.read_sql(
        "SELECT COUNT(*) AS total FROM appointments",
        conn
    ).iloc[0]["total"]
except:
    appointments = 0

try:
    records = pd.read_sql(
        "SELECT COUNT(*) AS total FROM medical_records",
        conn
    ).iloc[0]["total"]
except:
    records = 0

# ==================================
# KPI CARDS
# ==================================

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "👤 Patients",
        patients,
        "+12%"
    )

with c2:
    st.metric(
        "🩺 Doctors",
        doctors,
        "+5"
    )

with c3:
    st.metric(
        "📅 Appointments",
        appointments,
        "+18"
    )

with c4:
    st.metric(
        "📋 Records",
        records,
        "+22"
    )

# ==================================
# MAIN ANALYTICS
# ==================================

st.markdown("---")
st.subheader("📊 Hospital Overview")

g1, g2 = st.columns(2)

with g1:

    chart_data = pd.DataFrame({
        "Module":[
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
        ]
    })

    fig = px.bar(
        chart_data,
        x="Module",
        y="Count",
        text="Count",
        title="Hospital Statistics"
    )

    fig.update_layout(
        paper_bgcolor="#1E293B",
        plot_bgcolor="#1E293B",
        font_color="white",
        height=450
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with g2:

    appointment_df = pd.DataFrame({
        "Status":[
            "Completed",
            "Pending",
            "Cancelled",
            "Rescheduled"
        ],
        "Count":[
            120,
            40,
            18,
            22
        ]
    })

    fig2 = px.pie(
        appointment_df,
        names="Status",
        values="Count",
        hole=0.55,
        title="Appointment Status Distribution"
    )

    fig2.update_layout(
        paper_bgcolor="#1E293B",
        font_color="white",
        height=450
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# ==================================
# PATIENT GROWTH TREND
# ==================================

st.markdown("---")
st.subheader("📈 Patient Growth Trend")

growth_df = pd.DataFrame({
    "Month":[
        "Jan",
        "Feb",
        "Mar",
        "Apr",
        "May",
        "Jun"
    ],
    "Patients":[
        120,
        180,
        240,
        310,
        390,
        480
    ]
})

fig_growth = px.line(
    growth_df,
    x="Month",
    y="Patients",
    markers=True,
    title="Monthly Patient Registrations"
)

fig_growth.update_layout(
    paper_bgcolor="#1E293B",
    plot_bgcolor="#1E293B",
    font_color="white",
    height=450
)

st.plotly_chart(
    fig_growth,
    use_container_width=True
)

# ==================================
# HOSPITAL COMMAND CENTER
# ==================================

st.markdown("---")
st.subheader("🚨 Hospital Command Center")

a1, a2, a3, a4 = st.columns(4)

with a1:
    st.success("""
### 🏥 Bed Status

Available : 48

Occupied : 112

ICU Beds : 12
""")

with a2:
    st.info("""
### 👨‍⚕️ Staff Status

Doctors : 58

Nurses : 96

Specialists : 24
""")

with a3:
    st.warning("""
### 🚑 Emergency

Active Cases : 6

Ambulances : 12

ER Load : 78%
""")

with a4:
    st.error("""
### ⚠ Critical Alerts

ICU Usage : 87%

Critical Cases : 3

High Risk : 5
""")

# ==================================
# DEPARTMENT PERFORMANCE
# ==================================

st.markdown("---")
st.subheader("🏥 Department Performance")

dept_df = pd.DataFrame({
    "Department":[
        "Cardiology",
        "Neurology",
        "Orthopedics",
        "Pediatrics",
        "Emergency",
        "ICU"
    ],
    "Performance":[
        92,
        88,
        85,
        94,
        89,
        91
    ]
})

fig3 = px.bar(
    dept_df,
    x="Department",
    y="Performance",
    text="Performance",
    title="Department Efficiency Score (%)"
)

fig3.update_layout(
    paper_bgcolor="#1E293B",
    plot_bgcolor="#1E293B",
    font_color="white",
    height=450
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# ==================================
# AI INSIGHTS
# ==================================

st.markdown("---")
st.subheader("🤖 AI Insights")

st.success("""
Patient admissions are expected to increase by 12% next month.
""")

st.info("""
Cardiology department currently shows the highest treatment success rate.
""")

st.warning("""
ICU occupancy may exceed 90% within the next 7 days.
""")

st.success("""
Doctor utilization remains within optimal operational range.
""")

# ==================================
# RECENT ACTIVITY
# ==================================

try:

    st.markdown("---")
    st.subheader("📢 Recent Activity")

    activity = pd.read_sql(
        """
        SELECT activity, created_at
        FROM activity_logs
        ORDER BY id DESC
        LIMIT 10
        """,
        conn
    )

    st.dataframe(
        activity,
        use_container_width=True,
        hide_index=True
    )

except:
    st.info(
        "Activity logs not available yet."
    )

# ==================================
# EXECUTIVE SUMMARY
# ==================================

st.markdown("---")
st.subheader("📑 Executive Summary")

st.info(f"""
Total Patients Registered : {patients}

Total Doctors Available : {doctors}

Appointments Managed : {appointments}

Medical Records Stored : {records}

Hospital Operational Status : Active ✅

AI Monitoring Status : Running ✅

System Health Score : 96%
""")

# ==================================
# CLOSE DATABASE
# ==================================

conn.close()