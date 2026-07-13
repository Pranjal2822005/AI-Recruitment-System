import re

# Read Job Description
with open("data/jobs/software_engineer.txt", "r", encoding="utf-8") as file:
    jd = file.read()

print("\nJOB DESCRIPTION:\n")
print(jd)

# -----------------------------
# Branch Detection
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

print("\nRequired Branch:")
print(required_branch)

# -----------------------------
# Skill Detection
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

print("\nRequired Skills:")
for skill in required_skills:
    print("-", skill)

# -----------------------------
# CGPA Detection
# -----------------------------

cgpa = re.search(r'(\d+(\.\d+)?)\s*CGPA', jd, re.IGNORECASE)

if cgpa:
    minimum_cgpa = float(cgpa.group(1))
else:
    minimum_cgpa = 0.0

print("\nMinimum CGPA:")
print(minimum_cgpa)