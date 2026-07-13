import streamlit as st
import pandas as pd
import plotly.express as px

from utils.database import get_connection


def show_reports():

    st.title("🤖 AI Recruitment Analytics Dashboard")

    st.write(
        "Recruitment insights, candidate analysis and AI screening statistics"
    )


    conn = get_connection()


    students = pd.read_sql_query(
        "SELECT * FROM students",
        conn
    )


    jobs = pd.read_sql_query(
        "SELECT * FROM jobs",
        conn
    )


    resumes = pd.read_sql_query(
        "SELECT * FROM resume_data",
        conn
    )


    conn.close()



    # -----------------------------
    # KPI CARDS
    # -----------------------------

    col1, col2, col3, col4 = st.columns(4)


    with col1:
        st.metric(
            "👨‍🎓 Total Candidates",
            len(students)
        )


    with col2:
        st.metric(
            "💼 Available Jobs",
            len(jobs)
        )


    with col3:
        st.metric(
            "📄 Resumes Processed",
            len(resumes)
        )


    with col4:

        if len(resumes):

            avg_score = round(
                resumes["resume_score"].mean(),
                2
            )

        else:

            avg_score = 0


        st.metric(
            "⭐ Avg Resume Score",
            avg_score
        )


    st.divider()



    # -----------------------------
    # BRANCH ANALYSIS
    # -----------------------------

    st.subheader(
        "🎓 Candidate Distribution by Branch"
    )


    branch_data = (

        students["branch"]
        .fillna("Unknown")
        .value_counts()
        .reset_index()

    )


    branch_data.columns = [
        "Branch",
        "Count"
    ]


    fig = px.pie(
        branch_data,
        names="Branch",
        values="Count",
        hole=0.4
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )



    st.divider()



    # -----------------------------
    # SKILL ANALYSIS
    # -----------------------------

    st.subheader(
        "🔥 Most Common Skills"
    )


    skills = []


    for item in students["skills"].fillna(""):

        for skill in str(item).split(","):

            if skill.strip():

                skills.append(
                    skill.strip()
                )


    if skills:


        skill_df = (

            pd.Series(skills)
            .value_counts()
            .head(10)
            .reset_index()

        )


        skill_df.columns = [
            "Skill",
            "Count"
        ]



        skill_chart = px.bar(

            skill_df,

            x="Skill",

            y="Count",

            text="Count"

        )


        st.plotly_chart(

            skill_chart,

            use_container_width=True

        )



    st.divider()



    # -----------------------------
    # CGPA ANALYSIS
    # -----------------------------

    st.subheader(
        "📈 CGPA Distribution"
    )


    cgpa_chart = px.histogram(

        students,

        x="cgpa",

        nbins=10,

        title="Candidate Academic Performance"

    )


    st.plotly_chart(

        cgpa_chart,

        use_container_width=True

    )



    st.divider()



    # -----------------------------
    # RESUME SCORE ANALYSIS
    # -----------------------------

    st.subheader(
        "🏆 Resume Quality Analysis"
    )


    if len(resumes):


        resume_chart = px.histogram(

            resumes,

            x="resume_score",

            nbins=10

        )


        st.plotly_chart(

            resume_chart,

            use_container_width=True

        )


    else:

        st.info(
            "No resume data available"
        )



    st.divider()



    # -----------------------------
    # DATA TABLE
    # -----------------------------

    st.subheader(
        "📋 Candidate Database Preview"
    )


    st.dataframe(

        students.head(20),

        use_container_width=True

    )



    # -----------------------------
    # DOWNLOAD
    # -----------------------------

    csv = students.to_csv(
        index=False
    ).encode("utf-8")


    st.download_button(

        "📥 Download Candidate Data",

        csv,

        "candidate_database.csv",

        "text/csv"

    )