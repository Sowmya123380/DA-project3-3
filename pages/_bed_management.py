import streamlit as st
import sqlite3
import pandas as pd

st.title("🏥 Bed Management System")
st.caption("Manage hospital bed allocation and occupancy")

# ==========================================
# DATABASE CONNECTION
# ==========================================

conn = sqlite3.connect("healthcare.db")
conn.execute("""
CREATE TABLE IF NOT EXISTS beds(
    bed_id INTEGER PRIMARY KEY AUTOINCREMENT,
    ward TEXT,
    bed_type TEXT,
    status TEXT
)
""")

conn.commit()

# ==========================================
# ADD NEW BED
# ==========================================

st.subheader("➕ Add New Bed")

with st.form("bed_form"):

    col1, col2 = st.columns(2)

    with col1:
        ward = st.selectbox(
            "Ward",
            [
                "General Ward",
                "ICU",
                "Emergency",
                "Pediatrics",
                "Cardiology"
            ]
        )

    with col2:
        bed_type = st.selectbox(
            "Bed Type",
            [
                "Standard",
                "ICU",
                "Ventilator",
                "Private"
            ]
        )

    status = st.selectbox(
        "Status",
        [
            "Available",
            "Occupied",
            "Maintenance"
        ]
    )

    submit = st.form_submit_button("Add Bed")

if submit:

    conn.execute(
        """
        INSERT INTO beds
        (
            ward,
            bed_type,
            status
        )
        VALUES (?, ?, ?)
        """,
        (
            ward,
            bed_type,
            status
        )
    )

    conn.commit()

    st.success("✅ Bed Added Successfully")

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_sql(
    "SELECT * FROM beds",
    conn
)

# ==========================================
# DASHBOARD METRICS
# ==========================================

total_beds = len(df)

available = len(
    df[df["status"] == "Available"]
)

occupied = len(
    df[df["status"] == "Occupied"]
)

maintenance = len(
    df[df["status"] == "Maintenance"]
)

occupancy_rate = (
    round((occupied / total_beds) * 100, 1)
    if total_beds > 0 else 0
)

st.divider()

st.subheader("📊 Bed Utilization Dashboard")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "🛏 Total Beds",
        total_beds
    )

with c2:
    st.metric(
        "🟢 Available",
        available
    )

with c3:
    st.metric(
        "🔴 Occupied",
        occupied
    )

with c4:
    st.metric(
        "📈 Occupancy %",
        f"{occupancy_rate}%"
    )

# ==========================================
# OCCUPANCY STATUS
# ==========================================

st.divider()

st.subheader("🏥 Occupancy Status")

st.progress(
    occupancy_rate / 100
)

st.info(
    f"Current Bed Occupancy Rate: {occupancy_rate}%"
)

# ==========================================
# SEARCH BEDS
# ==========================================

st.divider()

st.subheader("🔍 Search Beds")

search = st.text_input(
    "Search by Ward"
)

if search:

    filtered_df = df[
        df["ward"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

else:
    filtered_df = df

# ==========================================
# VIEW INVENTORY
# ==========================================

st.subheader("📋 Bed Inventory")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# UPDATE BED STATUS
# ==========================================

if len(df) > 0:

    st.divider()

    st.subheader("✏️ Update Bed Status")

    selected_bed = st.selectbox(
        "Select Bed ID",
        df["bed_id"]
    )

    new_status = st.selectbox(
        "New Status",
        [
            "Available",
            "Occupied",
            "Maintenance"
        ]
    )

    if st.button("Update Status"):

        conn.execute(
            """
            UPDATE beds
            SET status = ?
            WHERE bed_id = ?
            """,
            (
                new_status,
                int(selected_bed)
            )
        )

        conn.commit()

        st.success(
            "✅ Bed Status Updated Successfully"
        )

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.success(
    f"""
    Hospital Capacity Summary

    Total Beds: {total_beds}
    Available: {available}
    Occupied: {occupied}
    Maintenance: {maintenance}
    """
)

conn.close()