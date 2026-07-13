# Read Job Description

file = open("job_descriptions/software_engineer.txt", "r")

jd = file.read()

file.close()


# -------------------------
# Extract Skills
# -------------------------

known_skills = [

    "Python",
    "SQL",
    "Git",
    "Machine Learning",
    "Excel",
    "Java",
    "C++",
    "HTML",
    "CSS",
    "JavaScript",
    "MATLAB",
    "Arduino",
    "STM32",
    "Embedded Systems",
    "VLSI",
    "Verilog"

]

required_skills = []

for skill in known_skills:

    if skill.lower() in jd.lower():

        required_skills.append(skill)


# -------------------------
# Extract CGPA
# -------------------------

minimum_cgpa = ""

for line in jd.split("\n"):

    if "Minimum CGPA" in line:

        minimum_cgpa = line.split(":")[1].strip()


# -------------------------
# Extract Projects
# -------------------------

minimum_projects = ""

for line in jd.split("\n"):

    if "Minimum Projects" in line:

        minimum_projects = line.split(":")[1].strip()


# -------------------------
# Internship
# -------------------------

internship_required = "No"

if "Internship Preferred" in jd:

    internship_required = "Preferred"


# -------------------------
# Branches
# -------------------------

branches = []

all_branches = [

    "Computer Science",
    "Information Technology",
    "Electronics",
    "Mechanical",
    "Civil",
    "Electrical"

]

for branch in all_branches:

    if branch in jd:

        branches.append(branch)


# -------------------------
# Print Everything
# -------------------------

print("=" * 40)

print("JOB REQUIREMENTS")

print("=" * 40)

print()

print("Skills:")

for skill in required_skills:

    print("-", skill)

print()

print("Minimum CGPA:", minimum_cgpa)

print()

print("Minimum Projects:", minimum_projects)

print()

print("Internship:", internship_required)

print()

print("Eligible Branches:")

for branch in branches:

    print("-", branch)