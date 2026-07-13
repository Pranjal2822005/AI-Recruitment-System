import pandas as pd

# Read cleaned dataset
df = pd.read_excel("data/student_data.xlsx")


# Separate input features (X)
X = df[
    [
        "study_hours",
        "attendance",
        "previous_marks",
        "sleep_hours"
    ]
]


# Separate output/target (y)
y = df["result"]


# Display X
print("Input Features (X):")
print(X)


# Display y
print("\nTarget Output (y):")
print(y)