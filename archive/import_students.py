import pandas as pd
import mysql.connector

# -----------------------------
# MySQL Connection
# -----------------------------

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Root@2822005",
    database="ai_recruitment_system"
)

cursor = conn.cursor()

# -----------------------------
# Read CSV
# -----------------------------

df = pd.read_csv("data/student_database.csv")

print(df.head())

print(df.columns)

# -----------------------------
# Insert Students
# -----------------------------

for _, row in df.iterrows():

    cursor.execute(
        """
        INSERT INTO students
        (
            name,
            branch,
            cgpa,
            skills,
            projects,
            internships
        )
        VALUES
        (%s,%s,%s,%s,%s,%s)
        """,
        (
            str(row["name"]),
            str(row["branch"]),
            float(row["cgpa"]),
            str(row["skills"]),
            int(row["projects"]),
            int(row["internships"])
        )
    )

conn.commit()

print("Students Imported Successfully!")

cursor.close()
conn.close()