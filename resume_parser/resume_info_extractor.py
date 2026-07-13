import re


# -----------------------------------
# Extract Name
# -----------------------------------

def extract_name(text):

    lines = text.split("\n")

    for line in lines[:8]:

        line = line.strip()

        if len(line) > 3 and len(line) < 50:

            if "@" not in line and "contact" not in line.lower():

                return line

    return "Unknown"


# -----------------------------------
# Extract Email
# -----------------------------------

def extract_email(text):

    match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    if match:

        return match.group()

    return ""


# -----------------------------------
# Extract Phone
# -----------------------------------

def extract_phone(text):

    match = re.search(
        r"(\+91[- ]?)?[6-9]\d{9}",
        text
    )

    if match:

        return match.group()

    return ""


# -----------------------------------
# Extract CGPA
# -----------------------------------

def extract_cgpa(text):

    patterns = [

        r"CGPA[: ]*([0-9]+\.[0-9]+)",

        r"CGPA[: ]*([0-9]+)",

        r"([0-9]+\.[0-9]+)\s*/\s*10",

        r"([0-9]+\.[0-9]+)\s*out of\s*10"

    ]

    for pattern in patterns:

        match = re.search(pattern, text, re.IGNORECASE)

        if match:

            try:

                value = float(match.group(1))

                if value <= 10:

                    return value

            except:

                pass

    return 0.0


# -----------------------------------
# Extract Branch
# -----------------------------------

def extract_branch(text):

    text = text.lower()

    # Electronics
    if (
        "electronics and communication engineering" in text
        or "electronics & communication engineering" in text
        or "electronics and communication" in text
        or "electronics & communication" in text
        or "ece" in text
        or "electronics engineering" in text
        or "vlsi" in text
        or "microelectronics" in text
    ):
        return "Electronics"

    # Computer Science
    elif (
        "computer science engineering" in text
        or "computer science" in text
        or "cse" in text
    ):
        return "Computer Science"

    # Information Technology
    elif (
        "information technology" in text
        or "it engineering" in text
        or "information technology engineering" in text
    ):
        return "Information Technology"

    # Electrical
    elif (
        "electrical engineering" in text
        or "electrical" in text
        or "eee" in text
    ):
        return "Electrical"

    # Mechanical
    elif (
        "mechanical engineering" in text
        or "mechanical" in text
    ):
        return "Mechanical"

    # Civil
    elif (
        "civil engineering" in text
        or "civil" in text
    ):
        return "Civil"

    # AI / Data Science
    elif (
        "artificial intelligence" in text
        or "machine learning" in text
        or "data science" in text
    ):
        return "AI / Data Science"

    return "Other"


# -----------------------------------
# Count Projects
# -----------------------------------

def extract_projects(text):

    text = text.lower()

    count = 0

    project_keywords = [
        "project",
        "projects",
        "academic project",
        "major project",
        "minor project"
    ]

    for keyword in project_keywords:

        count += text.count(keyword)

    if count == 0:

        return 0

    return min(count, 5)


# -----------------------------------
# Count Internships
# -----------------------------------

def extract_internships(text):

    text = text.lower()

    count = 0

    internship_keywords = [
        "internship",
        "intern",
        "industrial training",
        "summer internship"
    ]

    for keyword in internship_keywords:

        count += text.count(keyword)

    return min(count, 3)