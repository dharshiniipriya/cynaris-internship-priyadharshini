import pandas as pd

df = pd.read_csv(r"C:\Users\ELCOT\Documents\Internship_tasks\Pandas\Indian_cities.csv.csv")
filtered_df = df[df["Population"] > 100000]

print(filtered_df)
grouped_df = df.groupby("State")["Literacy_Rate"].mean()
print(grouped_df)
state_data = pd.DataFrame({
    "State": ["Tamil Nadu", "Kerala", "Karnataka"],
    "Capital": ["Chennai", "Thiruvananthapuram", "Bengaluru"]
})

merged_df = pd.merge(df, state_data, on="State", how="inner")

print(merged_df)

pivot_df = pd.pivot_table(
    df,
    values="Population",
    index="State",
    columns="Year",
    aggfunc="sum"
)

print(pivot_df)