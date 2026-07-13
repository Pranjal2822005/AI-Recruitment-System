def extract_resume_skills(text):

    skills_database = [

        "python",
        "java",
        "c++",
        "c",
        "sql",
        "mysql",
        "excel",
        "power bi",
        "tableau",

        "machine learning",
        "deep learning",
        "data analysis",
        "data science",
        "artificial intelligence",

        "tensorflow",
        "pytorch",
        "scikit-learn",
        "pandas",
        "numpy",

        "html",
        "css",
        "javascript",
        "react",
        "nodejs",

        "verilog",
        "vhdl",
        "vlsi",
        "cadence",
        "matlab",
        "embedded",
        "stm32",
        "arduino",
        "fpga",
        "rtl",
        "linux",
        "git"

    ]

    detected = []

    text = text.lower()

    for skill in skills_database:

        if skill in text:

            detected.append(skill)

    return sorted(list(set(detected)))