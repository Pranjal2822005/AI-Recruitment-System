import pandas as pd

# -----------------------------
# Load Student Database
# -----------------------------

df = pd.read_excel("data/student_database.xlsx")

# -----------------------------
# Job Requirements
# (Later these will come automatically
# from extract_jd_info.py)
# -----------------------------

required_skills = [
    "Python",
    "SQL",
    "Git",
    "Machine Learning",
    "Excel"
]

required_branch = [
    "Computer Science",
    "Information Technology",
    "Electronics"
]

minimum_cgpa = 8.0
minimum_projects = 2

# -----------------------------
# Match Every Student
# -----------------------------

scores = []

for index, student in df.iterrows():

    score = 0

    # Branch
    if student["branch"] in required_branch:
        score += 20

    # CGPA
    if student["cgpa"] >= minimum_cgpa:
        score += 20

    # Projects
    if student["projects"] >= minimum_projects:
        score += 15

    # Internship
    if student["internships"] >= 1:
        score += 15

    # Skills

    student_skills = student["skills"].split(", ")

    for skill in required_skills:

        if skill in student_skills:
            score += 10

    scores.append(score)

# -----------------------------
# Add Score Column
# -----------------------------

df["match_score"] = scores

# -----------------------------
# Sort Students
# -----------------------------

df = df.sort_values(
    by="match_score",
    ascending=False
)

# -----------------------------
# Show Top 10
# -----------------------------

print("=" * 60)
print("TOP 10 MATCHING STUDENTS")
print("=" * 60)

print()

print(df[
    [
        "name",
        "branch",
        "cgpa",
        "projects",
        "internships",
        "match_score"
    ]
].head(10))
