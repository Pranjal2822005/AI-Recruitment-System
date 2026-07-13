import pandas as pd
import joblib

from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score


# Read dataset

df = pd.read_excel("data/student_data.xlsx")


# Select input features

X = df[
    [
        "study_hours",
        "attendance",
        "previous_marks",
        "sleep_hours"
    ]
]


# Select target output

y = df["result"]


# Convert Pass/Fail into numbers

encoder = LabelEncoder()

y = encoder.fit_transform(y)


# Split data into training and testing

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Create Machine Learning model

model = LogisticRegression()


# Train the model

model.fit(X_train, y_train)


# Save trained model

joblib.dump(model, "student_model.pkl")


# Make predictions

y_prediction = model.predict(X_test)


# Calculate accuracy

accuracy = accuracy_score(
    y_test,
    y_prediction
)


print("Predicted Values:")
print(y_prediction)

print()

print("Actual Values:")
print(y_test)

print()

print("Model Accuracy:")
print(accuracy)

print()

print("Model saved successfully")