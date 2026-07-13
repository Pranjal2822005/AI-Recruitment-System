import pandas as pd
from io import BytesIO
from datetime import datetime


def generate_excel_report(candidates, job):

    output = BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        job_details = pd.DataFrame(
            {
                "Field": [
                    "Job Title",
                    "Required Skills",
                    "Minimum CGPA",
                    "Generated Date"
                ],

                "Value": [
                    job["job_title"],
                    job["required_skills"],
                    job["minimum_cgpa"],
                    datetime.now().strftime("%d-%m-%Y")
                ]
            }
        )


        job_details.to_excel(
            writer,
            sheet_name="Job Details",
            index=False
        )


        candidates.to_excel(
            writer,
            sheet_name="Candidate Ranking",
            index=False
        )


    output.seek(0)

    return output
