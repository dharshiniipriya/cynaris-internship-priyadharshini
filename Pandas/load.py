
import pandas as pd

# Load CSV dataset
df = pd.read_csv(r"C:\Users\ELCOT\Documents\Internship_tasks\Pandas\Indian_cities.csv.csv")

# Print dataset shape
print("Shape:")
print(df.shape)

# Print data types
print("\nData Types:")
print(df.dtypes)

# Print first 10 rows
print("\nFirst 10 Rows:")
print(df.head(10))
