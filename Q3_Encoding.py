#3.Encode categorical variables using LabelEncoder & OneHotEncoder

import pandas as pd
from sklearn.preprocessing import LabelEncoder, OneHotEncoder

# Create Dataset
data = {
    'Name': ['Jay', 'Rahul', 'Amit', 'Priya', 'Sneha'],
    'Gender': ['Male', 'Male', 'Male', 'Female', 'Female'],
    'City': ['Pune', 'Mumbai', 'Pune', 'Nashik', 'Mumbai']
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# Label Encoding
le = LabelEncoder()

df['Gender_Encoded'] = le.fit_transform(df['Gender'])

print("\nAfter Label Encoding:")
print(df[['Gender', 'Gender_Encoded']])

# One Hot Encoding
encoder = OneHotEncoder(sparse_output=False)

encoded = encoder.fit_transform(df[['City']])

encoded_df = pd.DataFrame(
    encoded,
    columns=encoder.get_feature_names_out(['City']),
    index=df.index
)

df = pd.concat([df, encoded_df], axis=1)

print("\nAfter Encoding:")
print(df)
