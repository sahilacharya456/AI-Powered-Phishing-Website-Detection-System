# import pandas as pd
# from url_features import extract_url_features

# # Load cleaned dataset
# df = pd.read_csv("data/dataset.csv")

# # Extract features for each URL
# feature_list = []

# for url in df['url']:
#     features = extract_url_features(url)
#     feature_list.append(features)

# # Convert to DataFrame
# features_df = pd.DataFrame(feature_list)

# # Add label column
# features_df['label'] = df['label']

# # Save to CSV
# features_df.to_csv("data/feature_dataset.csv", index=False)

# print("✅ Feature dataset saved to data/feature_dataset.csv with shape:", features_df.shape)



# feature_extraction/extract_features.py
from .url_features import extract_url_features

def extract_features(url: str) -> dict:
    """
    Return only the 8 URL-based features for model compatibility.
    """
    return extract_url_features(url)
