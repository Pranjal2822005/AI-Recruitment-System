import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity



def calculate_similarity(resume_text, job_text):

    documents = [
        str(resume_text),
        str(job_text)
    ]


    vectorizer = TfidfVectorizer(
        stop_words="english"
    )


    vectors = vectorizer.fit_transform(
        documents
    )


    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )


    return round(
        float(similarity[0][0]) * 100,
        2
    )



def rank_candidates(students, resumes, job_skills):


    results = []


    for _, student in students.iterrows():


        student_id = student["student_id"]


        resume_text = ""


        resume = resumes[
            resumes["student_id"] == student_id
        ]


        if len(resume):

            resume_text = resume.iloc[0]["resume_text"]

        else:

            resume_text = student["skills"]



        nlp_score = calculate_similarity(
            resume_text,
            job_skills
        )



        try:

            cgpa_score = (
                float(student["cgpa"])
                /
                10
            ) * 100

        except:

            cgpa_score = 0



        try:

            project_score = min(
                int(student["projects"]) * 20,
                100
            )

        except:

            project_score = 0



        try:

            internship_score = min(
                int(student["internships"]) * 30,
                100
            )

        except:

            internship_score = 0



        final_score = round(

            (
                nlp_score * 0.5
                +
                cgpa_score * 0.2
                +
                project_score * 0.2
                +
                internship_score * 0.1
            ),

            2

        )


        results.append(

            [
                student["name"],
                student["branch"],
                final_score,
                nlp_score,
                student["skills"],
                resume_text[:150]
            ]

        )



    result = pd.DataFrame(

        results,

        columns=[

            "Candidate",
            "Branch",
            "Final Score",
            "Resume Match",
            "Skills",
            "Resume Preview"

        ]

    )


    return result.sort_values(
        "Final Score",
        ascending=False
    )