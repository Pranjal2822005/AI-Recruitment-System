import streamlit as st
import pandas as pd

from utils.database import get_connection


def show_jobs():

    conn = get_connection()

    jobs = pd.read_sql_query(
        "SELECT * FROM jobs",
        conn
    )

    st.title("💼 Job Management")

    st.subheader("Current Jobs")

    st.dataframe(
        jobs,
        use_container_width=True
    )

    st.divider()

    st.subheader("Add New Job")

    title = st.text_input("Job Title")

    branch = st.selectbox(
        "Branch",
        [
            "Computer Science",
            "Information Technology",
            "Electronics",
            "Electrical",
            "Mechanical",
            "Civil"
        ]
    )

    cgpa = st.number_input(
        "Minimum CGPA",
        5.5,
        10.0,
        7.5,
        0.1
    )

    skills = st.text_area(
        "Required Skills",
        placeholder="Python, SQL, Machine Learning"
    )

    if st.button("Add Job"):

        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO jobs
            (job_title,branch,minimum_cgpa,required_skills)

            VALUES(%s,%s,%s,%s)
            """,
            (
                title,
                branch,
                cgpa,
                skills
            )
        )

        conn.commit()

        st.success("Job Added Successfully!")

        st.rerun()

    st.divider()

    st.subheader("Delete Job")

    job = st.selectbox(
        "Select Job",
        jobs["job_title"]
    )

    if st.button("Delete Selected Job"):

        cursor = conn.cursor()

        cursor.execute(

            "DELETE FROM jobs WHERE job_title=%s",

            (job,)
        )

        conn.commit()

        st.success("Job Deleted Successfully!")

        st.rerun()

    conn.close()