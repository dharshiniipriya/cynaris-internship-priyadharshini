import pandas as pd
df = pd.read_csv(r"C:\Users\ELCOT\Documents\Internship_tasks\data_load_clean_inspect\stud.csv")
print("DESCRIBE:")
print(df.describe())

print("\nINFO:")
df.info()

print("\nMISSING VALUES:")
print(df.isnull().sum())
