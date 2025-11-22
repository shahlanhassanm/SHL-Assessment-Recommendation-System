import pandas as pd

# Load the Excel file
df = pd.read_excel('data/Gen_AI-Dataset.xlsx')

print("=" * 60)
print("📊 SHL ASSESSMENT DATASET EXPLORATION")
print("=" * 60)

# Basic info
print(f"\n✅ Total Assessments: {len(df)}")
print(f"✅ Total Columns: {len(df.columns)}")

# Show column names
print("\n📋 Column Names:")
for i, col in enumerate(df.columns, 1):
    print(f"   {i}. {col}")

# Show first few rows
print("\n📝 First 3 Assessments:")
print(df.head(3))

# Data types
print("\n🔍 Data Types:")
print(df.dtypes)

# Missing values
print("\n⚠️ Missing Values:")
print(df.isnull().sum())
