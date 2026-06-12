import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# PAGE TITLE
# ==========================================

st.title("🏥 Resource Allocation Center")
st.caption("Hospital Resource Monitoring & Allocation Intelligence")

# ==========================================
# KPI METRICS
# ==========================================

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "🛏 Beds Available",
        "48",
        "+5"
    )

with c2:
    st.metric(
        "👨‍⚕️ Staff Available",
        "92",
        "+8"
    )

with c3:
    st.metric(
        "🚑 Ambulances",
        "12",
        "+2"
    )

with c4:
    st.metric(
        "💊 Medical Supplies",
        "94%",
        "+4%"
    )

# ==========================================
# RESOURCE STATUS
# ==========================================

st.divider()

st.subheader("📊 Resource Status")

r1, r2, r3 = st.columns(3)

with r1:

    st.success("""
    ### 🏥 Bed Resources

    General Beds : 120

    Occupied : 84

    Available : 36

    ICU Beds : 12
    """)

with r2:

    st.info("""
    ### 👨‍⚕️ Human Resources

    Doctors : 58

    Nurses : 96

    Specialists : 24

    Support Staff : 45
    """)

with r3:

    st.warning("""
    ### 🚑 Emergency Resources

    Ambulances : 12

    Available : 8

    Active Calls : 4

    Emergency Teams : 6
    """)

# ==========================================
# RESOURCE ALLOCATION TABLE
# ==========================================

st.divider()

st.subheader("📋 Current Resource Allocation")

allocation_df = pd.DataFrame({
    "Department":[
        "Emergency",
        "Cardiology",
        "Neurology",
        "Orthopedics",
        "Pediatrics",
        "ICU"
    ],
    "Beds Allocated":[
        25,
        18,
        15,
        20,
        12,
        10
    ],
    "Doctors":[
        12,
        10,
        8,
        7,
        6,
        15
    ],
    "Priority":[
        "High",
        "Medium",
        "Medium",
        "Medium",
        "Low",
        "Critical"
    ]
})

st.dataframe(
    allocation_df,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# RESOURCE ANALYTICS
# ==========================================

st.divider()

st.subheader("📈 Resource Allocation Analytics")

g1, g2 = st.columns(2)

with g1:

    resource_chart = pd.DataFrame({

        "Department":[
            "Emergency",
            "Cardiology",
            "Neurology",
            "Orthopedics",
            "Pediatrics",
            "ICU"
        ],

        "Beds":[
            25,
            18,
            15,
            20,
            12,
            10
        ]
    })

    fig1 = px.bar(
        resource_chart,
        x="Department",
        y="Beds",
        text="Beds",
        title="Department-wise Bed Allocation"
    )

    fig1.update_layout(
        paper_bgcolor="#1E293B",
        plot_bgcolor="#1E293B",
        font_color="white",
        height=450
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with g2:

    utilization = pd.DataFrame({

        "Month":[
            "Jan",
            "Feb",
            "Mar",
            "Apr",
            "May",
            "Jun"
        ],

        "Utilization":[
            62,
            68,
            72,
            78,
            84,
            91
        ]
    })

    fig2 = px.line(
        utilization,
        x="Month",
        y="Utilization",
        markers=True,
        title="Hospital Resource Utilization Trend (%)"
    )

    fig2.update_layout(
        paper_bgcolor="#1E293B",
        plot_bgcolor="#1E293B",
        font_color="white",
        height=450
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# ==========================================
# RESOURCE REQUESTS
# ==========================================

st.divider()

st.subheader("📝 Allocate Resources")

department = st.selectbox(
    "Department",
    [
        "Emergency",
        "Cardiology",
        "Neurology",
        "Orthopedics",
        "Pediatrics",
        "ICU"
    ]
)

resource_type = st.selectbox(
    "Resource Type",
    [
        "Beds",
        "Doctors",
        "Nurses",
        "Equipment",
        "Ambulances"
    ]
)

quantity = st.number_input(
    "Quantity",
    min_value=1,
    value=1
)

if st.button("Allocate Resource"):

    st.success(
        f"{quantity} {resource_type} allocated to {department} successfully ✅"
    )

# ==========================================
# AI RECOMMENDATIONS
# ==========================================

st.divider()

st.subheader("🤖 AI Resource Recommendations")

st.success("""
Increase ICU capacity by 10% due to rising critical admissions.
""")

st.info("""
Emergency department utilization is high.
Additional staff allocation recommended.
""")

st.warning("""
Orthopedics bed occupancy has exceeded 80%.
""")

# ==========================================
# LIVE STATUS
# ==========================================

st.divider()

st.subheader("🚨 Live Resource Status")

s1, s2, s3, s4 = st.columns(4)

with s1:
    st.success("🟢 Beds Available")

with s2:
    st.success("🟢 Staff Available")

with s3:
    st.warning("🟡 ICU Near Capacity")

with s4:
    st.success("🟢 Emergency Ready")

# ==========================================
# EXECUTIVE SUMMARY
# ==========================================

st.divider()

st.subheader("📑 Executive Summary")

st.info("""
Total Resources Monitored : 350+

Bed Utilization : 78%

Staff Availability : 92%

Emergency Readiness : 95%

Hospital Resource Status : Operational ✅
""")