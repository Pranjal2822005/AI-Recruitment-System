# Read the Job Description

file = open("job_descriptions/software_engineer.txt", "r")

jd = file.read()

file.close()


# Print the complete JD

print("Complete Job Description:\n")

print(jd)

print("\n--------------------------\n")


# Skills that our system knows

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


print("Required Skills:\n")


for skill in known_skills:

    if skill.lower() in jd.lower():

        print(skill)
        