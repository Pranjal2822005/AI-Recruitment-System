import mysql.connector
import pandas as pd

# -------------------------------
# Connect to MySQL
# -------------------------------

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Root@2822005",
    database="recruitment_system"
)

# -------------------------------
# Read Available Jobs
# -------------------------------

jobs = pd.read_sql("SELECT * FROM jobs", conn)

print("\nAVAILABLE JOBS\n")
print(jobs[["job_id", "job_title"]])

job_id = int(input("\nEnter Job ID: "))

selected_job = pd.read_sql(
    f"SELECT * FROM jobs WHERE job_id={job_id}",
    conn
)

required_branch = selected_job.iloc[0]["branch"]
minimum_cgpa = float(selected_job.iloc[0]["minimum_cgpa"])

required_skills = [
    skill.strip()
    for skill in selected_job.iloc[0]["required_skills"].split(",")
]

print("\nSelected Job")
print(selected_job)

students = pd.read_sql("SELECT * FROM students", conn)

conn.close()

# -------------------------------
# Matching
# -------------------------------

scores = []

for _, row in students.iterrows():

    score = 0

    if row["branch"] == required_branch:
        score += 30

    if row["cgpa"] >= minimum_cgpa:
        score += 20

    student_skills = row["skills"].lower()

    for skill in required_skills:
        if skill.lower() in student_skills:
            score += 10

    score += row["projects"] * 2
    score += row["internships"] * 5

    scores.append(score)

students["match_score"] = scores

students = students.sort_values(
    by="match_score",
    ascending=False
)

print("\nTOP 10 CANDIDATES\n")

print(
    students[
        [
            "student_id",
            "name",
            "branch",
            "cgpa",
            "match_score",
        ]
    ].head(10)
)