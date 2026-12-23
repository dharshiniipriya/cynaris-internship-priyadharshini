
import pandas as pd
from sklearn.preprocessing import LabelEncoder, OneHotEncoder, OrdinalEncoder

# Load dataset
df = pd.read_csv(r"C:\Users\ELCOT\Documents\Internship_tasks\week1\Pandas\Indian_cities.csv.csv")

print("Original Dataset:")
print(df.head())

# 1. Label Encoding
label_encoder = LabelEncoder()

df["State_Label"] = label_encoder.fit_transform(df["State"])

print("\nLabel Encoding:")
print(df[["State", "State_Label"]].head())

# 2. One Hot Encoding
onehot_encoder = OneHotEncoder(sparse_output=False, handle_unknown="ignore")

onehot_result = onehot_encoder.fit_transform(df[["State"]])

onehot_df = pd.DataFrame(
    onehot_result,
    columns=onehot_encoder.get_feature_names_out(["State"])
)

print("\nOne Hot Encoding:")
print(onehot_df.head())

# 3. Ordinal Encoding
ordinal_encoder = OrdinalEncoder()

df["State_Ordinal"] = ordinal_encoder.fit_transform(df[["State"]])

print("\nOrdinal Encoding:")
print(df[["State", "State_Ordinal"]].head())
