# Week 2 – Feature Engineering & Encoding

## 1. Encoding Categorical Columns

Applied three encoding techniques to the State column.

- LabelEncoder: Converts categorical values into numerical labels.
- OneHotEncoder: Converts categories into separate binary columns.
- OrdinalEncoder: Converts categories into numerical values.

### Trade-offs

- LabelEncoder is simple but may introduce an artificial order.
- OneHotEncoder avoids artificial ordering but creates more columns.
- OrdinalEncoder is compact but may introduce an artificial order.

## 2. Feature Scaling

Applied three scaling techniques to Latitude and Longitude.

- StandardScaler: Transforms data to mean 0 and standard deviation 1.
- MinMaxScaler: Scales values between 0 and 1.
- RobustScaler: Uses median and interquartile range.

Plotted distributions before and after scaling.

## 3. Feature Selection using SelectKBest

Used State as the target variable.

### Feature Scores

Feature Score
City_Encoded 6784.979349
Latitude 1239.895399
Longitude 230.597718

### Feature Importance

- City_Encoded: Highest score.
- Latitude: Second-highest score.
- Longitude: Third-highest score.

The dataset contains only three input features, so only three features could be selected instead of five.

## Conclusion

Completed encoding, feature scaling, and feature selection using Python and Scikit-learn.
