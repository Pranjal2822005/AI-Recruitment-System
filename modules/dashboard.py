import streamlit as st
import pandas as pd
import plotly.express as px


def show_dashboard(students, jobs):


    # ---------------------------------
    # HEADER BANNER
    # ---------------------------------

    st.markdown(
        """
        <div style="
        background: linear-gradient(90deg, #667eea, #764ba2);
        padding: 35px;
        border-radius: 20px;
        text-align:center;
        color:white;
        ">

        <h1 style="font-size:45px;color:white;">
        🤖 AI Recruitment Intelligence
        </h1>

        <h3 style="color:white;">
        Smart Resume Screening | NLP Matching | Candidate Ranking
        </h3>

        <p style="font-size:18px;color:white;">
        AI-powered recruitment analytics platform for intelligent hiring decisions
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )


    st.write("")


    # ---------------------------------
    # DEVELOPER PROFILE
    # ---------------------------------

    st.markdown(
        """
        <div style="
        background:#dbeafe;
        padding:25px;
        border-radius:15px;
        border-left:8px solid #2563eb;
        color:#111827;
        ">

        <h2 style="color:#1e3a8a;">
        👨‍💻 Project Developer
        </h2>

        <h3 style="color:#111827;">
        Pranjal Gupta
        </h3>

        <p style="
        font-size:18px;
        color:#374151;
        line-height:1.8;
        ">

        <b>Roll No:</b> 2310994570<br>

        <b>Program:</b> B.E. Electronics and Communication Engineering<br>

        <b>Branch:</b> ECE<br>

        <b>Batch:</b> 2023 - 2027<br>

        <b>Institute:</b> Chitkara University Institute of Engineering and Technology

        </p>

        </div>
        """,
        unsafe_allow_html=True
    )


    st.write("")

    st.divider()



    # ---------------------------------
    # KPI CARDS
    # ---------------------------------

    col1, col2, col3, col4 = st.columns(4)


    with col1:
        st.metric(
            "👨‍🎓 Total Candidates",
            len(students)
        )


    with col2:
        st.metric(
            "💼 Total Jobs",
            len(jobs)
        )


    with col3:

        if "cgpa" in students.columns:
            avg_cgpa = round(
                students["cgpa"].mean(),
                2
            )
        else:
            avg_cgpa = 0


        st.metric(
            "📈 Average CGPA",
            avg_cgpa
        )


    with col4:

        if "skills" in students.columns:
            skill_count = students["skills"].notna().sum()
        else:
            skill_count = 0


        st.metric(
            "🔥 Skilled Candidates",
            skill_count
        )


    st.divider()



    # ---------------------------------
    # BRANCH DISTRIBUTION
    # ---------------------------------

    st.subheader(
        "🎓 Candidate Distribution by Branch"
    )


    if "branch" in students.columns:

        branch_df = (
            students["branch"]
            .fillna("Unknown")
            .value_counts()
            .reset_index()
        )


        branch_df.columns = [
            "Branch",
            "Count"
        ]


        fig = px.pie(
            branch_df,
            names="Branch",
            values="Count",
            hole=0.4,
            title="Branch Distribution"
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )



    st.divider()



    # ---------------------------------
    # CGPA ANALYSIS
    # ---------------------------------

    st.subheader(
        "📊 Academic Performance Analysis"
    )


    if "cgpa" in students.columns:


        cgpa_fig = px.histogram(
            students,
            x="cgpa",
            nbins=10,
            title="CGPA Distribution"
        )


        st.plotly_chart(
            cgpa_fig,
            use_container_width=True
        )



    st.divider()



    # ---------------------------------
    # SKILL ANALYSIS
    # ---------------------------------

    st.subheader(
        "🔥 Candidate Skill Analysis"
    )


    if "skills" in students.columns:


        skill_list = []


        for item in students["skills"].fillna(""):

            for skill in str(item).split(","):

                if skill.strip():

                    skill_list.append(
                        skill.strip()
                    )


        if skill_list:


            skill_df = (
                pd.Series(skill_list)
                .value_counts()
                .head(10)
                .reset_index()
            )


            skill_df.columns = [
                "Skill",
                "Count"
            ]


            skill_fig = px.bar(
                skill_df,
                x="Skill",
                y="Count",
                text="Count",
                title="Top Skills Available"
            )


            st.plotly_chart(
                skill_fig,
                use_container_width=True
            )



    st.divider()



    # ---------------------------------
    # DATABASE PREVIEW
    # ---------------------------------

    st.subheader(
        "👥 Candidate Database Preview"
    )


    st.dataframe(
        students.head(10),
        use_container_width=True
    )