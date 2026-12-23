
import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

# 1. Create a sample dataset
data = {
    "Age": [22, 25, np.nan, 30, 28, 35],
    "Salary": [20000, 25000, 30000, np.nan, 35000, 40000],
    "City": ["Chennai", "Cuddalore", "Chennai", "Salem", np.nan, "Salem"],
    "Purchased": [0, 1, 0, 1, 1, 0]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# 2. Separate features and target
X = df.drop("Purchased", axis=1)
y = df["Purchased"]

# 3. Identify numerical and categorical columns
numeric_features = ["Age", "Salary"]
categorical_features = ["City"]

# 4. Create numerical preprocessing pipeline
numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="mean")),
    ("scaler", StandardScaler())
])

# 5. Create categorical preprocessing pipeline
categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# 6. Combine both pipelines
preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numeric_features),
    ("cat", categorical_pipeline, categorical_features)
])

# 7. Apply preprocessing
X_processed = preprocessor.fit_transform(X)

# 8. Display processed data
feature_names = preprocessor.get_feature_names_out()

processed_df = pd.DataFrame(
    X_processed,
    columns=feature_names
)

print("\nPreprocessed Dataset:")
print(processed_df)

print("\nTarget Values:")
print(y)
