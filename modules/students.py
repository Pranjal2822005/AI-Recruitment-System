import streamlit as st
import pandas as pd


def show_students(students):

    st.title("🎓 Student Database")

    # ----------------------------
    # Clean Missing Values
    # ----------------------------

    students = students.copy()

    students["name"] = students["name"].fillna("").astype(str)

    students["branch"] = (
        students["branch"]
        .fillna("Unknown")
        .astype(str)
    )

    students["cgpa"] = pd.to_numeric(
        students["cgpa"],
        errors="coerce"
    ).fillna(0)

    students["projects"] = pd.to_numeric(
        students["projects"],
        errors="coerce"
    ).fillna(0).astype(int)

    students["internships"] = pd.to_numeric(
        students["internships"],
        errors="coerce"
    ).fillna(0).astype(int)

    students["skills"] = students["skills"].fillna("")

    # ----------------------------
    # Search
    # ----------------------------

    search_name = st.text_input(
        "Search Student Name"
    )

    # ----------------------------
    # Branch Filter
    # ----------------------------

    branch_options = ["All"] + sorted(
        students["branch"].unique().tolist()
    )

    selected_branch = st.selectbox(
        "Select Branch",
        branch_options
    )

    # ----------------------------
    # CGPA Filter
    # ----------------------------

    min_cgpa = st.slider(
        "Minimum CGPA",
        0.0,
        10.0,
        0.0,
        0.1
    )

    # ----------------------------
    # Project Filter
    # ----------------------------

    min_projects = st.slider(
        "Minimum Projects",
        0,
        10,
        0
    )

    # ----------------------------
    # Internship Filter
    # ----------------------------

    min_internships = st.slider(
        "Minimum Internships",
        0,
        10,
        0
    )

    # ----------------------------
    # Apply Filters
    # ----------------------------

    filtered = students.copy()

    if search_name:

        filtered = filtered[
            filtered["name"].str.contains(
                search_name,
                case=False,
                na=False
            )
        ]

    if selected_branch != "All":

        filtered = filtered[
            filtered["branch"] == selected_branch
        ]

    filtered = filtered[
        filtered["cgpa"] >= min_cgpa
    ]

    filtered = filtered[
        filtered["projects"] >= min_projects
    ]

    filtered = filtered[
        filtered["internships"] >= min_internships
    ]

    # ----------------------------
    # Display
    # ----------------------------

    st.success(
        f"{len(filtered)} students found"
    )

    st.dataframe(
        filtered,
        width="stretch"
    )

    # ----------------------------
    # Download CSV
    # ----------------------------

    csv = filtered.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Filtered Students",
        data=csv,
        file_name="filtered_students.csv",
        mime="text/csv"
    )