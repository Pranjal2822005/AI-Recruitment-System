import joblib
import pandas as pd


# Load trained model

model = joblib.load("student_model.pkl")


# Take input from user

study_hours = float(input("Enter study hours: "))
attendance = float(input("Enter attendance percentage: "))
previous_marks = float(input("Enter previous marks: "))
sleep_hours = float(input("Enter sleep hours: "))


# Create input data

student_data = pd.DataFrame(
    [
        [
            study_hours,
            attendance,
            previous_marks,
            sleep_hours
        ]
    ],
    columns=[
        "study_hours",
        "attendance",
        "previous_marks",
        "sleep_hours"
    ]
)


# Prediction

prediction = model.predict(student_data)


# Convert prediction back

if prediction[0] == 1:
    print("Prediction: Pass")
else:
    print("Prediction: Fail")