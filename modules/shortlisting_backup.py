import streamlit as st
import pandas as pd

from utils.database import get_connection
from models.matching_engine import calculate_match_score
from utils.report_generator import generate_excel_report


def show_shortlisting():

    st.title("🤖 AI Candidate Shortlisting")

    conn = get_connection()

    jobs = pd.read_sql_query(
        "SELECT * FROM jobs",
        conn
    )

    students = pd.read_sql_query(
        "SELECT * FROM students",
        conn
    )

    if jobs.empty:
        st.warning("No jobs available.")
        conn.close()
        return

    selected_job_title = st.selectbox(
        "Select Job",
        jobs["job_title"]
    )

    selected_job = jobs[
        jobs["job_title"] == selected_job_title
    ].iloc[0]

    st.subheader("📌 Job Details")

    st.write("**Job Title:**", selected_job["job_title"])
    st.write("**Required Skills:**", selected_job["required_skills"])
    st.write("**Minimum CGPA:**", selected_job["minimum_cgpa"])

    if st.button("🔍 Find Best Candidates"):

        results = []

        for _, student in students.iterrows():

            resume = pd.read_sql_query(
                f"""
                SELECT detected_skills, resume_score
                FROM resume_data
                WHERE student_id={student['student_id']}
                """,
                conn
            )

            if not resume.empty:

                resume_skills = resume.iloc[0]["detected_skills"]
                resume_score = resume.iloc[0]["resume_score"]

            else:

                resume_skills = ""
                resume_score = 0

            score = calculate_match_score(
                student,
                selected_job,
                resume_score
            )

            results.append({

                "Name": student["name"],
                "Branch": student["branch"],
                "CGPA": student["cgpa"],
                "Resume Score": resume_score,
                "Projects": student["projects"],
                "Internships": student["internships"],
                "Skills": student["skills"],
                "Resume Skills": resume_skills,
                "Match Score": score

            })

        conn.close()

        result_df = pd.DataFrame(results)

        result_df = result_df.sort_values(
            by="Match Score",
            ascending=False
        )

        shortlisted_df = result_df[
            result_df["Match Score"] >= 70
        ]

        st.success(
            f"{len(shortlisted_df)} Candidates Shortlisted"
        )

        if shortlisted_df.empty:

            st.warning("No candidate scored above 70.")
            return

        shortlisted_df.insert(
            0,
            "Rank",
            range(1, len(shortlisted_df) + 1)
        )

        st.dataframe(
            shortlisted_df,
            use_container_width=True
        )

        excel_file = generate_excel_report(
            shortlisted_df,
            selected_job
        )

        st.download_button(
            "📥 Download Excel Report",
            data=excel_file,
            file_name="candidate_shortlist.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )