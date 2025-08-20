from sqlalchemy import create_engine
import pandas as pd

engine = create_engine("postgresql+psycopg2://energy_user:energy_pass@localhost:5432/energy_db")

df = pd.read_sql("SELECT version();", engine)
print(df)


# List tables
tables = engine.table_names()
print(tables)

# # Query data
# df = pd.read_sql("SELECT * FROM weather LIMIT 5;", engine)
# print(df)