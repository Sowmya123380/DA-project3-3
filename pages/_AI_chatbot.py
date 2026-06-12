import streamlit as st

st.title("🤖 HealthAI Chatbot")

st.write(
    "Ask healthcare-related questions and receive AI guidance."
)

user_query = st.text_input(
    "Ask HealthAI"
)

if user_query:

    query = user_query.lower()

    if "fever" in query:

        response = """
Possible Causes:
• Viral Infection
• Flu
• COVID-19

Recommendation:
• Drink plenty of fluids
• Take adequate rest
• Monitor body temperature
"""

    elif "body pain" in query or "body pains" in query:

        response = """
Possible Causes:
• Viral Fever
• Muscle Strain
• Fatigue
• Vitamin Deficiency

Recommendation:
• Rest properly
• Stay hydrated
• Consult a doctor if symptoms continue
"""

    elif "headache" in query:

        response = """
Possible Causes:
• Stress
• Migraine
• Dehydration

Recommendation:
• Take rest
• Drink water
• Reduce screen exposure
"""

    elif "cough" in query:

        response = """
Possible Causes:
• Common Cold
• Viral Infection
• Allergy

Recommendation:
• Warm fluids
• Rest
• Seek medical attention if severe
"""

    elif "diabetes" in query:

        response = """
Diabetes is a condition that affects blood sugar levels.

Common Symptoms:
• Frequent urination
• Increased thirst
• Fatigue
"""

    elif "heart" in query:

        response = """
Heart-related conditions require medical attention.

Warning Signs:
• Chest Pain
• Shortness of Breath
• Dizziness
"""

    else:

        response = """
Symptom not found in HealthAI Knowledge Base.

Try:
• Fever
• Headache
• Body Pain
• Cough
• Diabetes
• Heart Disease
"""

    st.success(response)

st.markdown("---")

st.info(
    "HealthAI Assistant • Educational Use Only"
)