import sqlite3

conn = sqlite3.connect("healthcare.db")
cursor = conn.cursor()

# ==================================
# MEDICAL RECORDS UPDATES
# ==================================

try:
    cursor.execute(
        "ALTER TABLE medical_records ADD COLUMN doctor_name TEXT"
    )
except:
    pass

try:
    cursor.execute(
        "ALTER TABLE medical_records ADD COLUMN visit_date TEXT"
    )
except:
    pass

# ==================================
# PATIENT LOGIN FIELDS
# ==================================

try:
    cursor.execute(
        "ALTER TABLE patients ADD COLUMN username TEXT"
    )
except:
    pass

try:
    cursor.execute(
        "ALTER TABLE patients ADD COLUMN password TEXT"
    )
except:
    pass

# ==================================
# DOCTOR LOGIN FIELDS
# ==================================

try:
    cursor.execute(
        "ALTER TABLE doctors ADD COLUMN username TEXT"
    )
except:
    pass

try:
    cursor.execute(
        "ALTER TABLE doctors ADD COLUMN password TEXT"
    )
except:
    pass
try:
    cursor.execute("""
    ALTER TABLE doctors
    ADD COLUMN availability TEXT
    """)
except:
    pass

try:
    cursor.execute("""
    ALTER TABLE doctors
    ADD COLUMN timing TEXT
    """)
except:
    pass
# ==================================
# ADMIN TABLE
# ==================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS admin(
    admin_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

# ==================================
# DEFAULT ADMIN
# ==================================

cursor.execute("""
INSERT OR IGNORE INTO admin
(username, password)
VALUES
('admin', 'admin123')
""")

# ==================================
# ACTIVITY LOGS TABLE
# ==================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS activity_logs(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    activity TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("Database Updated Successfully ✅")