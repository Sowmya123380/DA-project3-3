import plotly.express as px

data = pd.DataFrame({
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
    ]
})

fig = px.bar(
    data,
    x="Category",
    y="Count",
    title="Hospital Overview"
)

st.plotly_chart(
    fig,
    use_container_width=True
)