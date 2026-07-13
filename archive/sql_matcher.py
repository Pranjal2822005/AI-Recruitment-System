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
# Read Students
# -------------------------------
query = "SELECT * FROM students"

students = pd.read_sql(query, conn)

conn.close()

# -------------------------------
# Job Requirements
# -------------------------------

required_branch = "Computer Science"

required_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "Git",
    "Excel"
]

minimum_cgpa = 8.0

# -------------------------------
# Calculate Match Score
# -------------------------------

scores = []

for index, row in students.iterrows():

    score = 0

    # Branch Match
    if row["branch"] == required_branch:
        score += 30

    # CGPA Match
    if row["cgpa"] >= minimum_cgpa:
        score += 20

    # Skills Match
    student_skills = row["skills"]

    for skill in required_skills:
        if skill.lower() in student_skills.lower():
            score += 10

    # Projects
    score += row["projects"] * 2

    # Internships
    score += row["internships"] * 5

    scores.append(score)

students["match_score"] = scores

# -------------------------------
# Top Candidates
# -------------------------------

top = students.sort_values(
    by="match_score",
    ascending=False
)

print(top.head(20))