import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# --------------------------
# Load Dataset
# --------------------------

df = pd.read_csv("data/training_data.csv")

# --------------------------
# Encode Branch
# --------------------------

encoder = LabelEncoder()

df["branch"] = encoder.fit_transform(df["branch"])

# --------------------------
# Features
# --------------------------

X = df[[
    "branch",
    "cgpa",
    "projects",
    "internships",
    "certifications",
    "aptitude_score",
    "communication_score",
    "resume_score"
]]

# --------------------------
# Target
# --------------------------

y = df["selected"]

# --------------------------
# Split Data
# --------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# --------------------------
# Train Model
# --------------------------

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# --------------------------
# Prediction
# --------------------------

predictions = model.predict(X_test)

print("\nAccuracy")

print(accuracy_score(y_test, predictions))

print("\nClassification Report")

print(classification_report(y_test, predictions))

# --------------------------
# Save Model
# --------------------------

joblib.dump(model, "models/recruitment_model.pkl")

joblib.dump(encoder, "models/branch_encoder.pkl")

print("\nModel Saved Successfully!")