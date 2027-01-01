import pandas as pd

# Load the raw music dataset
df = pd.read_csv("data/raw/music_data.csv")

print("Original dataset shape:", df.shape)
print(df.head())

# Remove duplicate songs using their track IDs
df = df.drop_duplicates(subset="track_id")

print("After removing duplicates:", df.shape)

# Remove records without essential information
df = df.dropna(subset=["track_name", "artist_name"])

# Replace missing album names
df["album_name"] = df["album_name"].fillna("Unknown Album")

# Convert duration from milliseconds to minutes
df["duration_minutes"] = df["duration_ms"] / 60000

# Round duration to two decimal places
df["duration_minutes"] = df["duration_minutes"].round(2)

# Create the processed data folder if it doesn't exist
import os

os.makedirs("data/processed", exist_ok=True)

# Save cleaned data
df.to_csv("data/processed/clean_music_data.csv", index=False)

print("\nCleaning completed!")
print("Final dataset shape:", df.shape)
print(df.head())

