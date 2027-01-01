 
from data_loader import collect_music, save_music_data


# Artists we want to investigate
artists = [
    "Don Toliver",
    "Travis Scott",
    "Metro Boomin",
    "Wakadinali",
    "Mauru Gwash"
]

# Collect music
songs = collect_music(artists, limit=10)

# Save collected data
if songs:
    df = save_music_data(songs)

    print("\nDataset preview:")
    print(df.head())

    print("\nDataset information:")
    print(df.info())

else:
    print("No music data was collected.")


print(df.shape)

print(df["artist_name"].nunique())

print(df.isnull().sum())

print(df["track_id"].duplicated().sum())