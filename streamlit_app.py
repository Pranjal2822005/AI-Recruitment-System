import streamlit as st
import pandas as pd

# ---------------------------------
# IMPORT MODULES
# ---------------------------------

from utils.database import get_connection

from modules.dashboard import show_dashboard
from modules.students import show_students
from modules.jobs import show_jobs
from modules.resume_upload import show_resume_upload
from modules.jd_upload import show_jd_upload
from modules.ranking import show_ranking
from modules.reports import show_reports


# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="AI Recruitment System",
    page_icon="🤖",
    layout="wide"
)


# ---------------------------------
# DATABASE CONNECTION
# ---------------------------------

conn = get_connection()


students = pd.read_sql_query(
    "SELECT * FROM students",
    conn
)


jobs = pd.read_sql_query(
    "SELECT * FROM jobs",
    conn
)


conn.close()



# ---------------------------------
# SIDEBAR
# ---------------------------------

st.sidebar.title(
    "🤖 AI Recruitment System"
)


page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Students",
        "Jobs",
        "Resume Upload",
        "JD Upload",
        "AI Candidate Ranking",
        "Reports",
        "About"
    ]
)



# ---------------------------------
# DASHBOARD
# ---------------------------------

if page == "Dashboard":

    show_dashboard(
        students,
        jobs
    )



# ---------------------------------
# STUDENTS
# ---------------------------------

elif page == "Students":

    show_students(
        students
    )



# ---------------------------------
# JOBS
# ---------------------------------

elif page == "Jobs":

    show_jobs()



# ---------------------------------
# RESUME UPLOAD
# ---------------------------------

elif page == "Resume Upload":

    show_resume_upload()



# ---------------------------------
# JD UPLOAD
# ---------------------------------

elif page == "JD Upload":

    show_jd_upload()



# ---------------------------------
# AI CANDIDATE RANKING
# ---------------------------------

elif page == "AI Candidate Ranking":

    show_ranking()



# ---------------------------------
# REPORTS
# ---------------------------------

elif page == "Reports":

    show_reports()



# ---------------------------------
# ABOUT
# ---------------------------------

elif page == "About":

    st.title(
        "About Project"
    )


    st.write(
        """
## AI Recruitment System

An end-to-end AI-powered recruitment platform.

### Technologies Used

- Python
- Streamlit
- MySQL
- Pandas
- Scikit-Learn
- NLP
- PDF Processing


### Features

✅ Student Database

✅ Resume Upload

✅ Job Description Upload

✅ NLP Resume Matching

✅ AI Candidate Ranking

✅ Candidate Recommendation

✅ Recruitment Analytics Dashboard


Developed as an AI/ML Final Year Project.
"""
    )