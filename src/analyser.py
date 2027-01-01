
import pandas as pd

# Load our music dataset
df = pd.read_csv("data/raw/music_data.csv")

# Display the first five records
print("\n--- DATASET PREVIEW ---")
print(df.head())

# Display dataset dimensions
print("\n--- DATASET SHAPE ---")
print(df.shape)

# Display information about columns
print("\n--- DATASET INFORMATION ---")
df.info()

# Count missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# Display statistical information
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

# Check for duplicate track IDs
print("\n--- DUPLICATE TRACKS ---")
print(df.duplicated(subset=["track_id"]).sum())

# Check for invalid durations
print("\n--- INVALID DURATIONS ---")
print((df["duration_ms"] <= 0).sum())

# Check for empty song and artist names
print("\n--- EMPTY TEXT VALUES ---")
print((df["track_name"].str.strip() == "").sum())
print((df["artist_name"].str.strip() == "").sum())