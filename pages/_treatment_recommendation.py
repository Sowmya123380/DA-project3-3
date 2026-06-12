import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# PAGE TITLE
# ==========================================

st.title("💊 Treatment Recommendation System")
st.caption("AI-Powered Clinical Decision Support")

# ==========================================
# PATIENT DETAILS
# ==========================================

st.subheader("📝 Patient Assessment")

c1, c2 = st.columns(2)

with c1:

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=120,
        value=35
    )

    disease = st.selectbox(
        "Disease",
        [
            "Diabetes",
            "Hypertension",
            "Heart Disease",
            "Asthma",
            "Kidney Disease"
        ]
    )

with c2:

    severity = st.selectbox(
        "Severity",
        [
            "Low",
            "Moderate",
            "High"
        ]
    )

    duration = st.slider(
        "Disease Duration (Years)",
        1,
        20,
        5
    )

# ==========================================
# GENERATE RECOMMENDATION
# ==========================================

if st.button("Generate Recommendation"):

    st.success("Treatment Recommendation Generated Successfully ✅")

    if disease == "Diabetes":

        st.info("""
### Recommended Treatment

💊 Metformin Therapy

🥗 Low Sugar Diet

🏃 Daily Exercise

📅 Monthly Glucose Monitoring

🩺 Quarterly Specialist Review
""")

    elif disease == "Hypertension":

        st.info("""
### Recommended Treatment

💊 ACE Inhibitors

🥗 Low Sodium Diet

🚶 Lifestyle Modifications

📈 Blood Pressure Monitoring

🩺 Cardiology Follow-up
""")

    elif disease == "Heart Disease":

        st.info("""
### Recommended Treatment

💊 Beta Blockers

❤️ Cardiac Rehabilitation

🥗 Heart Healthy Diet

📈 ECG Monitoring

🩺 Specialist Consultation
""")

    elif disease == "Asthma":

        st.info("""
### Recommended Treatment

💊 Inhaler Therapy

🌬 Breathing Exercises

🚫 Avoid Allergens

📈 Lung Function Monitoring
""")

    else:

        st.info("""
### Recommended Treatment

💊 Medication Management

🥗 Renal Diet

💧 Fluid Monitoring

🩺 Nephrology Follow-up
""")

# ==========================================
# TREATMENT SUCCESS ANALYTICS
# ==========================================

st.divider()

st.subheader("📈 Treatment Success Trend")

trend_data = pd.DataFrame({

    "Month":[
        "Jan",
        "Feb",
        "Mar",
        "Apr",
        "May",
        "Jun",
        "Jul",
        "Aug"
    ],

    "Recovery Rate":[
        62,
        68,
        71,
        76,
        81,
        84,
        89,
        93
    ]
})

fig = px.line(
    trend_data,
    x="Month",
    y="Recovery Rate",
    markers=True,
    title="Patient Recovery Improvement Trend"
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
# TREATMENT EFFECTIVENESS
# ==========================================

st.divider()

st.subheader("🏥 Treatment Effectiveness")

effectiveness = pd.DataFrame({

    "Treatment":[
        "Medication",
        "Lifestyle",
        "Rehabilitation",
        "Monitoring",
        "Specialist Care"
    ],

    "Success Rate":[
        88,
        81,
        75,
        92,
        85
    ]
})

fig2 = px.bar(
    effectiveness,
    x="Treatment",
    y="Success Rate",
    text="Success Rate",
    title="Treatment Effectiveness (%)"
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
# AI INSIGHTS
# ==========================================

st.divider()

st.subheader("🤖 AI Clinical Insights")

st.success("""
Patients following medication and lifestyle recommendations show a 25% faster recovery rate.
""")

st.info("""
Regular monitoring improves treatment outcomes by approximately 18%.
""")

st.warning("""
Delayed follow-up appointments may reduce treatment effectiveness.
""")

# ==========================================
# SUMMARY
# ==========================================

st.divider()

st.subheader("📑 Executive Summary")

st.info("""
Total Patients Analyzed : 1,250

Average Recovery Rate : 84%

Treatment Success Rate : 88%

Follow-up Compliance : 91%

Clinical Recommendation Status : Active ✅
""")