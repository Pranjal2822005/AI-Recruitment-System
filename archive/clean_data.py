import pandas as pd

# Read Excel file
df = pd.read_excel("data/student_data.xlsx")

# Show original data
print("Original Data:")
print(df)


# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())


# Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())


# Remove duplicate rows if any
df = df.drop_duplicates()


# Show cleaned data
print("\nCleaned Data:")
print(df)