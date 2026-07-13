def calculate_match_score(student, job, resume_score=0):

    score = 0

    # -------------------------
    # Skill Matching (50 Marks)
    # -------------------------

    student_skills = str(student["skills"]).lower()
    job_skills = str(job["required_skills"]).lower()

    required_skills = [
        skill.strip()
        for skill in job_skills.split(",")
        if skill.strip()
    ]

    matched = 0

    for skill in required_skills:
        if skill in student_skills:
            matched += 1

    if len(required_skills) > 0:
        skill_score = (matched / len(required_skills)) * 50
    else:
        skill_score = 0

    score += skill_score

    # -------------------------
    # Resume Score (20 Marks)
    # -------------------------

    score += (float(resume_score) / 100) * 20

    # -------------------------
    # CGPA (15 Marks)
    # -------------------------

    cgpa = float(student["cgpa"])
    score += (cgpa / 10) * 15

    # -------------------------
    # Projects (10 Marks)
    # -------------------------

    projects = int(student["projects"])
    score += (min(projects, 5) / 5) * 10

    # -------------------------
    # Internships (5 Marks)
    # -------------------------

    internships = int(student["internships"])
    score += (min(internships, 3) / 3) * 5

    return round(score, 2)