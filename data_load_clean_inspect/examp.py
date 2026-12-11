
import pandas as pd
import json

print("\n========== DATA LOADING ==========")

df = pd.read_csv(r"C:\Users\ELCOT\Documents\Internship_tasks\data_load_clean_inspect\stud.csv")

print("\nOriginal Dataset:")
print(df)

print("\n========== DATA INSPECTION ==========")

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print("\n========== MISSING VALUES ==========")

print(df.isnull().sum())

print("\n========== DUPLICATE RECORDS ==========")

duplicate_count = int(df.duplicated().sum())

print("Duplicate Count:", duplicate_count)

print("\n========== DATA CLEANING ==========")

df = df.drop_duplicates()

df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

df["City"] = df["City"].fillna("Unknown")

df["Age"] = df["Age"].astype(int)
df["Marks"] = df["Marks"].round(2)

print("Data cleaning completed!")

print("\n========== CLEANED DATA ==========")

print(df)

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nRemaining Duplicates:")
print(df.duplicated().sum())

print("\n========== DATA QUALITY REPORT ==========")

report = {
    "total_rows": int(len(df)),
    "total_columns": int(len(df.columns)),
    "missing_values": int(df.isnull().sum().sum()),
    "duplicate_rows": int(df.duplicated().sum())
}

for key, value in report.items():
    print(key, ":", value)


df.to_csv("cleaned_students.csv", index=False)

print("\nCleaned CSV exported successfully!")


with open("data_quality_metrics.json", "w") as file:
    json.dump(report, file, indent=4)

print("\nData quality metrics saved successfully!")


print("\n========== TASK COMPLETED ==========")
