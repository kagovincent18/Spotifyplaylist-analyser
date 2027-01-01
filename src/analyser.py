import pandas as pd

#load the cleaned music dataset
df = pd.read_csv("data/processed/clean_music_data.csv")

print("\n--- CLEANED DATASET ---")
print(df.head())

print("\n--- CLEANED DATASET SHAPE ---")
print(df.shape)

# Basic statistical analysis
print("\n--- SONG DURATION STATISTICS ---")

print("Average duration:")
print(df["duration_minutes"].mean())

print("\nShortest song:")
print(df["duration_minutes"].min())

print("\nLongest song:")
print(df["duration_minutes"].max())

print("\nOverall statistical summary:")
print(df["duration_minutes"].describe())

print("\n--- song per artist statistics ---")
artist_counts = df["artist_name"].value_counts()
print(artist_counts)

print("\n--- 5 LONGEST SONGS ---")
print(df.sort_values(by="duration_minutes", ascending=False).head(5))