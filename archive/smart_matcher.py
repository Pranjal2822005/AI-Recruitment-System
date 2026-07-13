import mysql.connector
import pandas as pd
import re

# -----------------------------
# Read Job Description
# -----------------------------
with open("data/jobs/software_engineer.txt", "r", encoding="utf-8") as file:
    jd = file.read()

# -----------------------------
# Extract Branch
# -----------------------------
branches = [
    "Computer Science",
    "Information Technology",
    "Electronics",
    "Electrical",
    "Mechanical",
    "Civil"
]

required_branch = None

for branch in branches:
    if branch.lower() in jd.lower():
        required_branch = branch
        break

# -----------------------------
# Extract Skills
# -----------------------------
skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "Excel",
    "Git",
    "Java",
    "C++",
    "MATLAB",
    "VLSI",
    "Embedded C",
    "Arduino",
    "PCB Design",
    "AutoCAD",
    "STAAD Pro",
    "Revit",
    "PLC",
    "Power Systems"
]

required_skills = []

for skill in skills:
    if skill.lower() in jd.lower():
        required_skills.append(skill)

# -----------------------------
# Extract CGPA
# -----------------------------
cgpa = re.search(r'(\d+(\.\d+)?)\s*CGPA', jd)

if cgpa:
    minimum_cgpa = float(cgpa.group(1))
else:
    minimum_cgpa = 0

# -----------------------------
# Connect SQL
# -----------------------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Root@2822005",
    database="recruitment_system"
)

students = pd.read_sql("SELECT * FROM students", conn)

conn.close()

# -----------------------------
# Match Students
# -----------------------------
scores = []

for _, row in students.iterrows():

    score = 0

    if required_branch and row["branch"] == required_branch:
        score += 30

    if row["cgpa"] >= minimum_cgpa:
        score += 20

    for skill in required_skills:
        if skill.lower() in row["skills"].lower():
            score += 10

    score += row["projects"] * 2
    score += row["internships"] * 5

    scores.append(score)

students["match_score"] = scores

students = students.sort_values(
    by="match_score",
    ascending=False
)

print(students.head(10))