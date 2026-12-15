
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\ELCOT\Documents\Internship_tasks\Pandas\Indian_cities.csv.csv")
df.hist(figsize=(12, 8), bins=20)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 6))
sns.heatmap(df.select_dtypes(include="number").corr(),
            annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

categorical_columns = df.select_dtypes(include=["object", "str"]).columns

if len(categorical_columns) > 0:
    column = categorical_columns[0]

    plt.figure(figsize=(10, 5))
    df[column].value_counts().head(10).plot(kind="bar")
    plt.title(f"Top 10 Categories in {column}")
    plt.xlabel(column)
    plt.ylabel("Count")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
