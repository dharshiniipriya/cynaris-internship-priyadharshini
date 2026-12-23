# End-to-End Preprocessing Pipeline

## Objective

To build an end-to-end preprocessing pipeline using Scikit-learn.

## Dataset

A sample dataset containing:

- Age
- Salary
- City
- Purchased

## Preprocessing Steps

1. Separated input features and target.
2. Handled missing numerical values using mean imputation.
3. Handled missing categorical values using most frequent imputation.
4. Applied StandardScaler to numerical features.
5. Applied OneHotEncoder to categorical features.
6. Combined preprocessing steps using ColumnTransformer and Pipeline.

## Result

The preprocessing pipeline executed successfully.
Missing values were handled, numerical features were scaled, and categorical features were encoded.

## Conclusion

The end-to-end preprocessing pipeline successfully transformed the sample dataset into a machine-learning-ready format.

## Execution Results

- Total records processed: 6
- Numerical columns: Age and Salary
- Categorical column: City
- Missing values handled successfully.
- Preprocessed output generated successfully.
