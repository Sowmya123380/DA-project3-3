import sqlite3

conn = sqlite3.connect("healthcare.db")
cursor = conn.cursor()

# ==================================
# SHOW ALL TABLES
# ==================================

cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table';"
)

tables = cursor.fetchall()

print("\n==============================")
print("DATABASE TABLES")
print("==============================")

for table in tables:
    print(table[0])

# ==================================
# SHOW PATIENTS TABLE STRUCTURE
# ==================================

print("\n==============================")
print("PATIENTS TABLE")
print("==============================")

try:

    cursor.execute(
        "PRAGMA table_info(patients)"
    )

    for row in cursor.fetchall():
        print(row)

except Exception as e:
    print("Error:", e)

# ==================================
# SHOW DOCTORS TABLE STRUCTURE
# ==================================

print("\n==============================")
print("DOCTORS TABLE")
print("==============================")

try:

    cursor.execute(
        "PRAGMA table_info(doctors)"
    )

    for row in cursor.fetchall():
        print(row)

except Exception as e:
    print("Error:", e)

# ==================================
# SHOW APPOINTMENTS TABLE STRUCTURE
# ==================================

print("\n==============================")
print("APPOINTMENTS TABLE")
print("==============================")

try:

    cursor.execute(
        "PRAGMA table_info(appointments)"
    )

    for row in cursor.fetchall():
        print(row)

except Exception as e:
    print("Error:", e)

# ==================================
# SHOW MEDICAL RECORDS TABLE STRUCTURE
# ==================================

print("\n==============================")
print("MEDICAL RECORDS TABLE")
print("==============================")

try:

    cursor.execute(
        "PRAGMA table_info(medical_records)"
    )

    for row in cursor.fetchall():
        print(row)

except Exception as e:
    print("Error:", e)

# ==================================
# SHOW BEDS TABLE STRUCTURE
# ==================================

print("\n==============================")
print("BEDS TABLE")
print("==============================")

try:

    cursor.execute(
        "PRAGMA table_info(beds)"
    )

    for row in cursor.fetchall():
        print(row)

except Exception as e:
    print("Error:", e)

conn.close()

print("\n==============================")
print("DATABASE CHECK COMPLETED ✅")
print("==============================")