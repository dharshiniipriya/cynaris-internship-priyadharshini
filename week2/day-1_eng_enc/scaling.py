
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler

# Load dataset
df = pd.read_csv(r"C:\Users\ELCOT\Documents\Internship_tasks\week1\Pandas\Indian_cities.csv.csv")

# Select numerical columns
numeric_columns = ["Latitude", "Longitude"]
data = df[numeric_columns]

# Apply StandardScaler
standard_scaler = StandardScaler()
standard_scaled = standard_scaler.fit_transform(data)

# Apply MinMaxScaler
minmax_scaler = MinMaxScaler()
minmax_scaled = minmax_scaler.fit_transform(data)

# Apply RobustScaler
robust_scaler = RobustScaler()
robust_scaled = robust_scaler.fit_transform(data)

# Display scaled outputs
print("Original Data:")
print(data.head())

print("\nStandardScaler Output:")
print(pd.DataFrame(standard_scaled, columns=numeric_columns).head())

print("\nMinMaxScaler Output:")
print(pd.DataFrame(minmax_scaled, columns=numeric_columns).head())

print("\nRobustScaler Output:")
print(pd.DataFrame(robust_scaled, columns=numeric_columns).head())

# Plot distributions before and after scaling
fig, axes = plt.subplots(4, 2, figsize=(6, 8))

datasets = [
    ("Original Data", data),
    ("StandardScaler", pd.DataFrame(standard_scaled, columns=numeric_columns)),
    ("MinMaxScaler", pd.DataFrame(minmax_scaled, columns=numeric_columns)),
    ("RobustScaler", pd.DataFrame(robust_scaled, columns=numeric_columns))
]

for i, (title, dataset) in enumerate(datasets):
    for j, column in enumerate(numeric_columns):
        axes[i, j].hist(dataset[column], bins=20, edgecolor="black")
        axes[i, j].set_title(f"{title} - {column}")
        axes[i, j].set_xlabel(column)
        axes[i, j].set_ylabel("Frequency")

plt.tight_layout()
plt.show()
