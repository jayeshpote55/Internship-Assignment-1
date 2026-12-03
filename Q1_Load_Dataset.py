### 1.Load a dataset using Pandas and summarize basic stats (.info(), .describe()).

import pandas as pd
# Create Dataset
data = {
    'Name': ['Jay', 'Rahul', 'Amit', 'Priya', 'Sneha'],
    'Age': [19, 20, 21, 22, 19],
    'Marks': [85, 90, 78, 95, 88],
    'City': ['Pune', 'Mumbai', 'Pune', 'Nashik', 'Mumbai']
}
df = pd.DataFrame(data)
# Display Dataset
print("Original Dataset:")
print(df)
# Dataset Information
print("\nDataset Information:")
df.info()
# Statistical Summary
print("\nStatistical Summary:")
print(df.describe())

