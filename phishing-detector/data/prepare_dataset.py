import pandas as pd

df = pd.read_csv("data/malicious_phish.csv")

# 🔁 Use correct column name (lowercase)
df['label'] = df['type'].apply(lambda x: 1 if x == 'phishing' else 0)

# 🧹 Clean and keep only useful columns
df = df[['url', 'label']]
df.drop_duplicates(inplace=True)

# 💾 Save the cleaned dataset
df.to_csv("data/dataset.csv", index=False)

print(f"✅ Cleaned dataset saved to data/dataset.csv with {len(df)} entries.")
