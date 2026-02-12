import pandas as pd
from cleaner import DataCleaningPipeline

# 1. Create a "Messy" dataset
data = {
    'Full Name': ['Meghana Mareedu', 'John Doe ', '  Jane Smith', 'Meghana Mareedu', 'Bob Wilson'],
    'Age': [25, 30, 22, 25, 150],  # 150 is an outlier
    'Joining Date': ['2023-01-01', 'Jan 5, 2023', '2023/05/10', '2023-01-01', None],
    'Salary': [95000, 80000, None, 95000, 75000]
}
df_messy = pd.DataFrame(data)

print("--- Original Messy Data ---")
print(df_messy)
print("\n")

# 2. Run the cleaning pipeline
pipeline = DataCleaningPipeline(df_messy)

cleaned_df = (pipeline
    .standardize_column_names()
    .strip_whitespace(['full_name'])
    .drop_duplicates()
    .handle_missing_values({'salary': 'median', 'joining_date': '2023-01-01'})
    .convert_types({'joining_date': 'datetime', 'age': 'int'})
    .remove_outliers_iqr('age')
    .get_data())

print("--- Final Cleaned Data ---")
print(cleaned_df)
print("\n--- Data Info ---")
print(cleaned_df.info())
