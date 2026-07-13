import pandas as pd
import random
from faker import Faker

fake = Faker("en_IN")

branches = {
    "Computer Science": [
        "Python", "SQL", "Machine Learning", "Git",
        "Java", "JavaScript", "HTML", "CSS"
    ],

    "Information Technology": [
        "Python", "SQL", "Linux", "Git",
        "Java", "Excel", "JavaScript"
    ],

    "Electronics": [
        "C", "C++", "MATLAB", "VLSI",
        "PCB Design", "Arduino", "STM32"
    ],

    "Electrical": [
        "PLC", "Power Systems", "MATLAB",
        "Python", "Embedded C"
    ],

    "Mechanical": [
        "SolidWorks", "AutoCAD",
        "Manufacturing", "MATLAB"
    ],

    "Civil": [
        "AutoCAD", "STAAD Pro",
        "Surveying", "Revit",
        "Construction Management"
    ]
}

students = []

for i in range(5000):

    branch = random.choice(list(branches.keys()))

    cgpa = round(random.uniform(5.5, 10), 2)

    projects = random.randint(0, 6)

    internships = random.randint(0, 3)

    certifications = random.randint(0, 5)

    aptitude = random.randint(40, 100)

    communication = random.randint(40, 100)

    resume_score = random.randint(40, 100)

    skills = random.sample(branches[branch], 4)

    # ------------------------
    # Target Variable
    # ------------------------

    selected = 0

    if (
        cgpa >= 8
        and projects >= 2
        and internships >= 1
        and aptitude >= 70
        and communication >= 60
    ):
        selected = 1

    students.append({

        "name": fake.name(),

        "branch": branch,

        "cgpa": cgpa,

        "skills": ",".join(skills),

        "projects": projects,

        "internships": internships,

        "certifications": certifications,

        "aptitude_score": aptitude,

        "communication_score": communication,

        "resume_score": resume_score,

        "selected": selected

    })

df = pd.DataFrame(students)

df.to_csv(
    "data/training_data.csv",
    index=False
)

print(df.head())

print("\nDataset Shape:")

print(df.shape)