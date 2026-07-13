def extract_jd_skills(text):

    skills_list = [

        "python",
        "java",
        "c++",
        "sql",
        "machine learning",
        "deep learning",
        "tensorflow",
        "pytorch",
        "excel",
        "verilog",
        "cadence",
        "matlab",
        "aws",
        "html",
        "css",
        "javascript"

    ]


    found = []


    text = text.lower()


    for skill in skills_list:

        if skill in text:

            found.append(skill)


    return found
