from sqlalchemy import *

engine = create_engine("sqlite:///healthcare.db")

metadata = MetaData()

patients = Table(
    "patients",
    metadata,
    Column("patient_id", Integer, primary_key=True),
    Column("name", String(100)),
    Column("age", Integer),
    Column("gender", String(20)),
    Column("blood_group", String(10))
)

metadata.create_all(engine)

print("Tables Created Successfully")