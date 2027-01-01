import pandas as pd
import matplotlib.pyplot as plt
import os

# Load cleaned music dataset
df = pd.read_csv("data/processed/clean_music_data.csv")

# Create folder for visualisations
os.makedirs("visualizations", exist_ok=True)


# =====================================
# CHART 1: SONG DURATION DISTRIBUTION
# =====================================

plt.figure(figsize=(10, 5))

plt.hist(
    df["duration_minutes"],
    bins=8,
    edgecolor="black"
)

plt.title("Distribution of Song Durations")
plt.xlabel("Duration (Minutes)")
plt.ylabel("Number of Songs")

plt.tight_layout()
plt.savefig("visualizations/song_duration_distribution.png")
plt.show()


# =====================================
# CHART 2: TOP 10 ARTISTS
# =====================================

artist_counts = df["artist_name"].value_counts().head(10)

plt.figure(figsize=(12, 6))

artist_counts.plot(kind="bar")

plt.title("Top 10 Artists by Number of Songs")
plt.xlabel("Artist")
plt.ylabel("Number of Songs")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.savefig("visualizations/top_10_artists.png")
plt.show()


print("\nVisualisations saved successfully!")