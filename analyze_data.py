import pandas as pd

df = pd.read_csv('data/shl_assessments.csv')

print("=" * 80)
print("📊 DATASET ANALYSIS")
print("=" * 80)

print(f"\n✅ Total Records: {len(df)}")
print(f"✅ Columns: {list(df.columns)}")

print("\n📝 Sample Queries (First 5):")
for i, row in df.head(5).iterrows():
    print(f"\n{i+1}. Query: {row['Query'][:80]}...")
    print(f"   URL: {row['Assessment_url'][:80]}...")

print("\n📊 Query Length Statistics:")
print(df['Query'].str.len().describe())

# Check for missing values
print("\n⚠️  Missing Values:")
print(df.isnull().sum())
