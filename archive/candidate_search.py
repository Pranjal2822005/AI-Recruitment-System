import mysql.connector
import pandas as pd

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Root@2822005",
    database="recruitment_system"
)

query = """
SELECT *
FROM students
"""

df = pd.read_sql(query, conn)

print(df.head())

conn.close()
