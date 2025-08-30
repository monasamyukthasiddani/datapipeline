import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.impute import SimpleImputer
import os

# Step 1: Load data
print(" Loading data...")
data = pd.read_csv("sample_data.csv")
print("Original Data:\n", data)

# Step 2: Preprocess and Transform
print("\n Preprocessing started...")

# Handle missing values
imputer = SimpleImputer(strategy='mean')
data['Age'] = imputer.fit_transform(data[['Age']])
data['Salary'] = imputer.fit_transform(data[['Salary']])

# Encode categorical values
label_encoder = LabelEncoder()
data['Country'] = label_encoder.fit_transform(data['Country'])
data['Purchased'] = label_encoder.fit_transform(data['Purchased'])

# Scale numerical features
scaler = StandardScaler()
data[['Age', 'Salary']] = scaler.fit_transform(data[['Age', 'Salary']])

print("\n Transformed Data:\n", data.head())

# Step 3: Save cleaned data
data.to_csv("cleaned_data.csv", index=False)
data.to_excel("cleaned_data.xlsx", index=False)
print("\n Data saved as 'cleaned_data.csv' and 'cleaned_data.xlsx'.")

# Optional: Open Excel file automatically (Windows only)
os.startfile("cleaned_data.xlsx")
