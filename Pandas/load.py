
import pandas as pd

df = pd.read_csv(r"C:\Users\ELCOT\Documents\Internship_tasks\Pandas\Indian_cities.csv.csv")

print("Shape:")
print(df.shape)

print("\nData Types:")
print(df.dtypes)

print("\nFirst 10 Rows:")
print(df.head(10))
