import pandas as pd
from sklearn.preprocessing import LabelEncoder


# Read dataset
df = pd.read_excel("data/student_data.xlsx")


# Separate features and target

X = df[
    [
        "study_hours",
        "attendance",
        "previous_marks",
        "sleep_hours"
    ]
]

y = df["result"]


# Create encoder
encoder = LabelEncoder()


# Convert Pass/Fail into numbers
y_encoded = encoder.fit_transform(y)


# Display original target
print("Original Result:")
print(y)


# Display encoded target
print("\nEncoded Result:")
print(y_encoded)