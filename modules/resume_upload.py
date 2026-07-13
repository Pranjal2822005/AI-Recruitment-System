import streamlit as st

from utils.database import get_connection

from resume_parser.pdf_reader import extract_resume_text
from resume_parser.skill_extractor import extract_resume_skills

from resume_parser.resume_info_extractor import (
    extract_name,
    extract_branch,
    extract_cgpa,
    extract_projects,
    extract_internships,
)


# -----------------------------------
# Resume Score
# -----------------------------------

def calculate_resume_score(resume_text, skills):

    score = 0

    score += min(len(skills) * 5, 40)

    text = resume_text.lower()

    if "project" in text:
        score += 20

    if "internship" in text or "intern" in text:
        score += 20

    if "education" in text or "b.tech" in text or "b.e" in text:
        score += 10

    if "@" in text:
        score += 5

    if any(ch.isdigit() for ch in resume_text):
        score += 5

    return min(score, 100)


# -----------------------------------
# Resume Upload
# -----------------------------------

def show_resume_upload():

    st.title("📄 Resume Upload System")

    uploaded_files = st.file_uploader(
        "Upload Resume PDFs",
        type=["pdf"],
        accept_multiple_files=True
    )

    if not uploaded_files:
        return

    st.success(f"{len(uploaded_files)} Resume(s) Uploaded")

    for file in uploaded_files:

        st.divider()

        st.subheader(file.name)

        resume_text = extract_resume_text(file)

        st.subheader("Extracted Resume")

        st.text_area(
            "Resume Text",
            resume_text[:1500],
            height=220,
            key=file.name
        )

        skills = extract_resume_skills(resume_text)

        st.subheader("Detected Skills")

        if skills:
            st.success(", ".join(skills))
        else:
            st.warning("No skills detected")

        # --------------------------
        # Extract Resume Information
        # --------------------------

        candidate_name = extract_name(resume_text)

        branch = extract_branch(resume_text)

        cgpa = extract_cgpa(resume_text)

        projects = extract_projects(resume_text)

        internships = extract_internships(resume_text)

        st.subheader("Extracted Candidate Information")

        st.write("**Name:**", candidate_name)

        st.write("**Branch:**", branch)

        st.write("**CGPA:**", cgpa)

        st.write("**Projects:**", projects)

        st.write("**Internships:**", internships)

        resume_score = calculate_resume_score(
            resume_text,
            skills
        )

        st.metric(
            "Resume Score",
            f"{resume_score}/100"
        )

        if st.button(
            f"💾 Save {file.name}",
            key=f"save_{file.name}"
        ):

            save_candidate(
                candidate_name,
                branch,
                cgpa,
                projects,
                internships,
                resume_text,
                skills,
                resume_score
            )

            st.success("✅ Resume Saved Successfully")


# -----------------------------------
# Save Candidate
# -----------------------------------

def save_candidate(
    name,
    branch,
    cgpa,
    projects,
    internships,
    resume_text,
    skills,
    resume_score
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT student_id FROM students WHERE name=%s",
        (name,)
    )

    existing = cursor.fetchone()

    if existing:

        student_id = existing[0]

        cursor.execute(
            """
            UPDATE students
            SET
                branch=%s,
                cgpa=%s,
                skills=%s,
                projects=%s,
                internships=%s
            WHERE student_id=%s
            """,
            (
                branch,
                cgpa,
                ", ".join(skills),
                projects,
                internships,
                student_id
            )
        )

    else:

        cursor.execute(
            """
            INSERT INTO students
            (
                name,
                branch,
                cgpa,
                skills,
                projects,
                internships
            )
            VALUES
            (%s,%s,%s,%s,%s,%s)
            """,
            (
                name,
                branch,
                cgpa,
                ", ".join(skills),
                projects,
                internships
            )
        )

        student_id = cursor.lastrowid

    cursor.execute(
        "SELECT resume_id FROM resume_data WHERE student_id=%s",
        (student_id,)
    )

    if cursor.fetchone():

        cursor.execute(
            """
            UPDATE resume_data
            SET
                resume_text=%s,
                detected_skills=%s,
                resume_score=%s
            WHERE student_id=%s
            """,
            (
                resume_text,
                ", ".join(skills),
                resume_score,
                student_id
            )
        )

    else:

        cursor.execute(
            """
            INSERT INTO resume_data
            (
                student_id,
                resume_text,
                detected_skills,
                resume_score
            )
            VALUES
            (%s,%s,%s,%s)
            """,
            (
                student_id,
                resume_text,
                ", ".join(skills),
                resume_score
            )
        )

    conn.commit()

    cursor.close()

    conn.close()