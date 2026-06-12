from sqlalchemy import create_engine

engine = create_engine("sqlite:///healthcare.db")

print("Database Created Successfully")