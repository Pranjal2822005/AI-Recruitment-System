import re


def extract_job_title(text):

    lines = text.split("\n")


    for line in lines:

        if "engineer" in line.lower():

            return line.strip()


        if "developer" in line.lower():

            return line.strip()


        if "intern" in line.lower():

            return line.strip()


    return "Unknown Position"



def extract_cgpa(text):

    pattern = r'(\d+\.\d+)'

    matches = re.findall(
        pattern,
        text
    )


    for value in matches:

        cgpa = float(value)


        if 5 <= cgpa <= 10:

            return cgpa


    return 7.0