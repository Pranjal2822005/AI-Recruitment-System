# Open the Job Description file
file = open("job_descriptions/software_engineer.txt", "r")

# Read everything inside the file
jd = file.read()

# Close the file
file.close()

# Print the Job Description
print("Job Description:\n")
print(jd)