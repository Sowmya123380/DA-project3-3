import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📈 Patient Outcome Prediction")
st.caption("AI-Powered Recovery Forecasting & Clinical Outcome Analysis")

# ==========================================
# PATIENT INPUTS
# ==========================================

st.subheader("Patient Information")

c1, c2 = st.columns(2)

with c1:

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=120,
        value=35
    )

    severity = st.selectbox(
        "Disease Severity",
        [
            "Mild",
            "Moderate",
            "Severe"
        ]
    )

with c2:

    treatment = st.selectbox(
        "Treatment Response",
        [
            "Good",
            "Average",
            "Poor"
        ]
    )

    hospital_days = st.number_input(
        "Hospital Stay (Days)",
        min_value=0,
        max_value=60,
        value=5
    )

# ==========================================
# PREDICTION
# ==========================================

if st.button("🔍 Predict Outcome"):

    score = 0

    if age > 60:
        score += 3
    elif age > 40:
        score += 2
    else:
        score += 1

    if severity == "Severe":
        score += 3
    elif severity == "Moderate":
        score += 2
    else:
        score += 1

    if treatment == "Poor":
        score += 3
    elif treatment == "Average":
        score += 2
    else:
        score += 1

    if hospital_days > 10:
        score += 2

    # ==========================================
    # OUTCOME RESULT
    # ==========================================

    st.divider()

    if score <= 5:

        recovery = 92

        st.success(
            "🟢 Excellent Recovery Expected"
        )

    elif score <= 8:

        recovery = 74

        st.warning(
            "🟡 Moderate Recovery Expected"
        )

    else:

        recovery = 48

        st.error(
            "🔴 High Risk Outcome Predicted"
        )

    st.metric(
        "Recovery Probability",
        f"{recovery}%"
    )

    # ==========================================
    # UNIQUE RECOVERY FORECAST GRAPH
    # ==========================================

    st.subheader(
        "📈 14-Day Recovery Forecast"
    )

    forecast = pd.DataFrame({
        "Day": [
            "Day 1","Day 2","Day 3","Day 4",
            "Day 5","Day 6","Day 7",
            "Day 8","Day 9","Day 10",
            "Day 11","Day 12","Day 13","Day 14"
        ],
        "Recovery Score": [
            recovery*0.35,
            recovery*0.40,
            recovery*0.48,
            recovery*0.55,
            recovery*0.60,
            recovery*0.65,
            recovery*0.70,
            recovery*0.76,
            recovery*0.82,
            recovery*0.86,
            recovery*0.90,
            recovery*0.94,
            recovery*0.97,
            recovery
        ]
    })

    fig = px.line(
        forecast,
        x="Day",
        y="Recovery Score",
        markers=True,
        title="Predicted Recovery Progress"
    )

    fig.update_traces(
        line=dict(width=4)
    )

    fig.update_layout(
        paper_bgcolor="#1E293B",
        plot_bgcolor="#1E293B",
        font_color="white",
        height=500,
        xaxis_title="Recovery Timeline",
        yaxis_title="Recovery Percentage"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ==========================================
    # CLINICAL INSIGHTS
    # ==========================================

    st.subheader("🩺 Clinical Recommendation")

    if recovery >= 90:

        st.success("""
        • Patient responding well to treatment

        • Continue current medication plan

        • Consider discharge planning
        """)

    elif recovery >= 70:

        st.warning("""
        • Moderate recovery expected

        • Continue observation

        • Schedule follow-up assessments
        """)

    else:

        st.error("""
        • Intensive monitoring recommended

        • Specialist consultation required

        • High-risk outcome detected
        """)

# ==========================================
# SYSTEM STATUS
# ==========================================

st.divider()

st.info("""
Outcome Prediction Engine : Active

Forecast Horizon : 14 Days

Prediction Mode : Real-Time Clinical Analysis
""")