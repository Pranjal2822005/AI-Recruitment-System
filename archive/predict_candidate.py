import joblib
import pandas as pd

# --------------------------
# Load Model
# --------------------------

model = joblib.load("models/recruitment_model.pkl")

encoder = joblib.load("models/branch_encoder.pkl")

# --------------------------
# User Input
# --------------------------

print("Recruitment Prediction\n")

branch = input("Branch: ")

cgpa = float(input("CGPA: "))

projects = int(input("Projects: "))

internships = int(input("Internships: "))

certifications = int(input("Certifications: "))

aptitude = int(input("Aptitude Score: "))

communication = int(input("Communication Score: "))

resume = int(input("Resume Score: "))

# --------------------------
# Encode Branch
# --------------------------

branch = encoder.transform([branch])[0]

# --------------------------
# Create DataFrame
# --------------------------

candidate = pd.DataFrame({

    "branch":[branch],

    "cgpa":[cgpa],

    "projects":[projects],

    "internships":[internships],

    "certifications":[certifications],

    "aptitude_score":[aptitude],

    "communication_score":[communication],

    "resume_score":[resume]

})

# --------------------------
# Prediction
# --------------------------

prediction = model.predict(candidate)[0]

probability = model.predict_proba(candidate)[0][1]

print("\nPrediction")

if prediction == 1:
    print("Likely to be Selected")
else:
    print("Likely to be Rejected")

print(f"Selection Probability: {probability*100:.2f}%")
