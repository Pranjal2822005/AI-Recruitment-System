import streamlit as st
import pandas as pd

from utils.database import get_connection
from modules.nlp_matcher import rank_candidates



def get_skill_explanation(candidate_skills, job_skills):

    candidate_skills = str(candidate_skills).lower()
    job_skills = str(job_skills).lower()


    candidate_list = [
        x.strip()
        for x in candidate_skills.split(",")
    ]


    job_list = [
        x.strip()
        for x in job_skills.split(",")
    ]


    matched = []

    missing = []


    for skill in job_list:

        if skill in candidate_list:

            matched.append(skill)

        else:

            missing.append(skill)


    return matched, missing



def show_ranking():


    st.title(
        "🧠 AI Candidate Ranking System"
    )


    conn = get_connection()


    students = pd.read_sql_query(
        "SELECT * FROM students",
        conn
    )


    resumes = pd.read_sql_query(
        "SELECT * FROM resume_data",
        conn
    )


    jobs = pd.read_sql_query(
        "SELECT * FROM jobs",
        conn
    )


    conn.close()



    if len(jobs)==0:

        st.warning(
            "No jobs available"
        )

        return



    job_title = st.selectbox(

        "Select Job",

        jobs["job_title"]

    )



    job = jobs[

        jobs["job_title"] == job_title

    ].iloc[0]



    required_skills = str(
        job["required_skills"]
    )



    minimum_cgpa = float(
        job["minimum_cgpa"]
    )



    branch = str(
        job["branch"]
    )



    st.subheader(
        "📌 Job Requirements"
    )


    st.write(
        "Skills:",
        required_skills
    )


    st.write(
        "Minimum CGPA:",
        minimum_cgpa
    )


    st.write(
        "Branch:",
        branch
    )



    # AI Ranking

    ranking = rank_candidates(

        students,

        resumes,

        required_skills

    )



    ranking.insert(

        0,

        "Rank",

        range(
            1,
            len(ranking)+1
        )

    )



    st.divider()


    st.subheader(
        "🏆 Ranked Candidates"
    )


    st.dataframe(

        ranking.head(20),

        use_container_width=True

    )



    st.divider()


    st.subheader(
        "🔍 AI Explanation"
    )


    candidate_name = st.selectbox(

        "Select Candidate",

        ranking["Candidate"]

    )


    candidate = ranking[

        ranking["Candidate"] == candidate_name

    ].iloc[0]



    matched, missing = get_skill_explanation(

        candidate["Skills"],

        required_skills

    )



    st.write(
        "Candidate:",
        candidate["Candidate"]
    )


    st.metric(

        "Final AI Score",

        str(candidate["Final Score"])+"%"

    )


    st.subheader(
        "✅ Strengths"
    )


    if matched:

        for skill in matched:

            st.success(
                "✔ "+skill
            )

    else:

        st.write(
            "No direct skill matches found"
        )



    st.subheader(
        "❌ Missing Skills"
    )


    if missing:

        for skill in missing:

            st.error(
                skill
            )

    else:

        st.success(
            "All required skills matched"
        )



    st.subheader(
        "📌 Recommendation"
    )



    score = candidate["Final Score"]


    if score >= 85:

        st.success(
            "⭐⭐⭐⭐⭐ Highly Recommended"
        )


    elif score >= 70:

        st.warning(
            "⭐⭐⭐⭐ Recommended"
        )


    else:

        st.error(
            "⭐⭐ Needs Improvement"
        )



    st.download_button(

        "📥 Download Ranking Report",

        ranking.to_csv(index=False),

        "AI_candidate_ranking.csv",

        "text/csv"

    )