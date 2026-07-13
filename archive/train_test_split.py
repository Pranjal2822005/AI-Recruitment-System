import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder


# Read dataset
df = pd.read_excel("data/student_data.xlsx")


# Separate features
X = df[
    [
        "study_hours",
        "attendance",
        "previous_marks",
        "sleep_hours"
    ]
]


# Separate target
y = df["result"]


# Convert Pass/Fail into numbers
encoder = LabelEncoder()
y = encoder.fit_transform(y)


# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Display training data
print("Training Features:")
print(X_train)

print("\nTesting Features:")
print(X_test)


print("\nTraining Labels:")
print(y_train)

print("\nTesting Labels:")
print(y_test)