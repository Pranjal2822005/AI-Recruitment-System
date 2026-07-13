import streamlit as st

from jd_parser.pdf_reader import extract_jd_text
from jd_parser.skill_extractor import extract_jd_skills
from jd_parser.jd_info_extractor import (
    extract_job_title,
    extract_cgpa
)

from utils.database import get_connection


def show_jd_upload():

    st.title("📄 Job Description Analyzer")


    uploaded_file = st.file_uploader(
        "Upload Job Description PDF",
        type=["pdf"]
    )


    if uploaded_file is None:

        st.info("Upload JD PDF")

        return



    # Extract JD Text

    jd_text = extract_jd_text(
        uploaded_file
    )


    st.subheader(
        "Extracted JD Text"
    )


    st.text_area(
        "JD Content",
        jd_text,
        height=200
    )



    # Extract Skills

    skills = extract_jd_skills(
        jd_text
    )


    st.subheader(
        "Detected Required Skills"
    )


    st.success(
        ", ".join(skills)
    )



    # -------------------------
    # AUTO EXTRACT INFORMATION
    # -------------------------


    detected_title = extract_job_title(
        jd_text
    )


    detected_cgpa = extract_cgpa(
        jd_text
    )



    st.divider()


    st.header(
        "💼 Save Job To Database"
    )


    job_title = st.text_input(
        "Job Title",
        value=detected_title
    )


    branch = st.selectbox(
        "Branch",
        [
            "Computer Science",
            "Information Technology",
            "Electronics",
            "Electrical",
            "Mechanical"
        ]
    )


    minimum_cgpa = st.number_input(
        "Minimum CGPA",
        min_value=5.0,
        max_value=10.0,
        value=float(detected_cgpa),
        step=0.1
    )


    st.write(
        "Skills:",
        skills
    )



    if st.button(
        "💾 Save Job"
    ):


        conn = get_connection()

        cursor = conn.cursor()



        cursor.execute(
            """
            INSERT INTO jobs
            (
            job_title,
            branch,
            minimum_cgpa,
            required_skills
            )

            VALUES
            (%s,%s,%s,%s)

            """,

            (
                job_title,
                branch,
                minimum_cgpa,
                ", ".join(skills)
            )
        )


        conn.commit()


        cursor.close()

        conn.close()



        st.success(
            "✅ Job Saved Successfully"
        )