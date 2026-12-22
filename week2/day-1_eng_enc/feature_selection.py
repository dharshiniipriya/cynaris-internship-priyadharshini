
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.feature_selection import SelectKBest, chi2

# Load dataset
df = pd.read_csv(r"C:\Users\ELCOT\Documents\Internship_tasks\week1\Pandas\Indian_cities.csv.csv")

# Encode City column
city_encoder = LabelEncoder()
df["City_Encoded"] = city_encoder.fit_transform(df["City"])

# Encode State (target)
state_encoder = LabelEncoder()
y = state_encoder.fit_transform(df["State"])

# Select input features
X = df[["City_Encoded", "Latitude", "Longitude"]]

# Apply SelectKBest
selector = SelectKBest(score_func=chi2, k="all")
X_selected = selector.fit_transform(X, y)

# Display feature scores
feature_scores = pd.DataFrame({
    "Feature": X.columns,
    "Score": selector.scores_
})

feature_scores = feature_scores.sort_values(
    by="Score", ascending=False
)

print("Feature Scores:")
print(feature_scores)

# Display top 5 features
print("\nTop Features:")
print(feature_scores.head(5))
