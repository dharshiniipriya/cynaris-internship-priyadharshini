import pandas as pd
import os
df = pd.read_csv(r"C:\Users\ELCOT\Documents\Internship_tasks\Pandas\Indian_cities.csv.csv")
df.to_csv("cleaned_data.csv", index=False)

df.to_parquet("cleaned_data.parquet", index=False)

csv_size = os.path.getsize("cleaned_data.csv")

parquet_size = os.path.getsize("cleaned_data.parquet")

print("CSV Size:", csv_size, "bytes")
print("Parquet Size:", parquet_size, "bytes")