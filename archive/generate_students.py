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

for i in range(1000):

    branch = random.choice(list(branches.keys()))

    students.append({
        "student_id": i + 1,
        "name": fake.name(),
        "branch": branch,
        "cgpa": round(random.uniform(5.5, 10.0), 2),
        "skills": ", ".join(random.sample(branches[branch], 4)),
        "projects": random.randint(0, 6),
        "internships": random.randint(0, 3)
    })

df = pd.DataFrame(students)

df.to_csv("data/student_database.csv", index=False)
df.to_excel("data/student_database.xlsx", index=False)

print(df.head())
print("\nCreated", len(df), "students successfully!")