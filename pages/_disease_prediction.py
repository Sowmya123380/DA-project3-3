import streamlit as st

st.title("🩺 Disease Prediction")
st.caption("AI-Assisted Health Risk Assessment")

st.subheader("Patient Health Parameters")

c1, c2 = st.columns(2)

with c1:
    glucose = st.number_input(
        "Glucose Level",
        min_value=0,
        max_value=300,
        value=100
    )

    bmi = st.number_input(
        "BMI",
        min_value=10.0,
        max_value=60.0,
        value=25.0
    )

with c2:
    bp = st.number_input(
        "Blood Pressure",
        min_value=50,
        max_value=250,
        value=120
    )

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=120,
        value=30
    )

st.divider()

if st.button("🔍 Predict Risk"):

    score = 0

    if glucose > 140:
        score += 1

    if bp > 140:
        score += 1

    if bmi > 30:
        score += 1

    if age > 50:
        score += 1

    st.subheader("Prediction Result")

    if score >= 3:

        st.error(
            "🔴 High Risk Detected"
        )

        st.warning("""
        Recommendation:
        • Immediate medical consultation
        • Regular monitoring
        • Lifestyle modifications
        """)

    elif score >= 2:

        st.warning(
            "🟡 Moderate Risk"
        )

        st.info("""
        Recommendation:
        • Follow-up health screening
        • Exercise regularly
        • Monitor diet
        """)

    else:

        st.success(
            "🟢 Low Risk"
        )

        st.info("""
        Recommendation:
        • Maintain healthy lifestyle
        • Regular checkups
        • Continue preventive care
        """)

st.divider()

st.subheader("📋 Risk Factors")

st.info("""
High Glucose > 140

High Blood Pressure > 140

Obesity BMI > 30

Age > 50
""")