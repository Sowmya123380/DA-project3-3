import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# STAFF SCHEDULING
# ==========================================

st.title("👨‍⚕️ Staff Scheduling System")
st.caption("Hospital Workforce Planning & Shift Management")

# ==========================================
# KPI METRICS
# ==========================================

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "Doctors On Duty",
        "24",
        "+3"
    )

with c2:
    st.metric(
        "Nurses Active",
        "56",
        "+5"
    )

with c3:
    st.metric(
        "Night Shift Staff",
        "18",
        "+2"
    )

with c4:
    st.metric(
        "Attendance Rate",
        "96%",
        "+1%"
    )

# ==========================================
# STAFF AVAILABILITY TREND
# ==========================================

st.divider()

st.subheader("📈 Weekly Staff Availability Trend")

staff_data = pd.DataFrame({
    "Day":[
        "Mon",
        "Tue",
        "Wed",
        "Thu",
        "Fri",
        "Sat",
        "Sun"
    ],
    "Doctors":[
        24,
        26,
        25,
        28,
        30,
        22,
        20
    ],
    "Nurses":[
        48,
        50,
        52,
        55,
        58,
        45,
        42
    ]
})

fig = px.line(
    staff_data,
    x="Day",
    y=["Doctors", "Nurses"],
    markers=True,
    title="Staff Availability Throughout The Week"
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

# ==========================================
# TODAY'S SCHEDULE
# ==========================================

st.divider()

st.subheader("📅 Today's Staff Schedule")

schedule_df = pd.DataFrame({

    "Doctor":[
        "Dr. Sharma",
        "Dr. Patel",
        "Dr. Rao",
        "Dr. Kumar",
        "Dr. Singh"
    ],

    "Department":[
        "Cardiology",
        "Neurology",
        "Orthopedics",
        "General Medicine",
        "Pediatrics"
    ],

    "Shift":[
        "Morning",
        "Evening",
        "Morning",
        "Night",
        "Evening"
    ],

    "Working Hours":[
        "8 AM - 4 PM",
        "2 PM - 10 PM",
        "8 AM - 4 PM",
        "10 PM - 6 AM",
        "2 PM - 10 PM"
    ]
})

st.dataframe(
    schedule_df,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# SHIFT ASSIGNMENT
# ==========================================

st.divider()

st.subheader("➕ Assign Staff Shift")

doctor = st.text_input(
    "Doctor Name"
)

department = st.selectbox(
    "Department",
    [
        "Cardiology",
        "Neurology",
        "Orthopedics",
        "General Medicine",
        "Pediatrics"
    ]
)

shift = st.selectbox(
    "Shift",
    [
        "Morning",
        "Evening",
        "Night"
    ]
)

if st.button("Assign Shift"):

    st.success(
        f"{doctor} assigned to {shift} shift successfully ✅"
    )

# ==========================================
# AI RECOMMENDATIONS
# ==========================================

st.divider()

st.subheader("🤖 AI Scheduling Recommendations")

st.info("""
• Emergency Department requires 2 additional nurses.

• ICU staffing is currently optimal.

• Weekend staffing should be increased by 15%.

• Night shift workload expected to rise tomorrow.

• Cardiology department has the highest patient load this week.
""")

# ==========================================
# LIVE STATUS
# ==========================================

st.divider()

st.subheader("🚨 Live Staff Status")

s1, s2, s3, s4 = st.columns(4)

with s1:
    st.success("🟢 Doctors Available")

with s2:
    st.success("🟢 Nurses Available")

with s3:
    st.warning("🟡 High ICU Workload")

with s4:
    st.success("🟢 Scheduling Active")
    