# 2.Handle missing data using mean/median imputation.


import pandas as pd
import numpy as np

# Create Dataset with Missing Values
data = {
    'Name': ['Jay', 'Rahul', 'Amit', 'Priya', 'Sneha'],
    'Age': [19, 20, np.nan, 22, 21],
    'Marks': [85, np.nan, 78, 95, 88]
}

df = pd.DataFrame(data)

# Display Original Dataset
print("Original Dataset:")
print(df)

# Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Mean Imputation
df['Age'] = df['Age'].fillna(df['Age'].mean())

# Median Imputation
df['Marks'] = df['Marks'].fillna(df['Marks'].median())

# Display Final Dataset
print("\nDataset After Imputation:")
print(df)

# Check Missing Values Again
print("\nMissing Values After Imputation:")
print(df.isnull().sum())
