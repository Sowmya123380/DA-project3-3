import sqlite3

conn = sqlite3.connect("healthcare.db")

with open("database/schema.sql", "r") as f:
    conn.executescript(f.read())

conn.commit()
conn.close()

print("Database Initialized Successfully")