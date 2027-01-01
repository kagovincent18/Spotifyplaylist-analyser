
import requests
import pandas as pd


def search_music(artist_name, limit=10):
    """Retrieve music information from the iTunes API."""

    url = "https://itunes.apple.com/search"

    params = {
        "term": artist_name,
        "entity": "song",
        "limit": limit
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        return data["results"]

    except requests.exceptions.RequestException as error:
        print(f"API error for {artist_name}: {error}")
        return []


def collect_music(artists, limit=10):
    """Collect songs from multiple artists."""

    all_songs = []

    for artist in artists:

        print(f"Collecting songs by {artist}...")

        songs = search_music(artist, limit)

        for song in songs:

            # Extract only the information we need
            music = {
                "track_name": song.get("trackName"),
                "artist_name": song.get("artistName"),
                "album_name": song.get("collectionName"),
                "duration_ms": song.get("trackTimeMillis"),
                "track_price": song.get("trackPrice"),
                "track_id": song.get("trackId")
            }

            all_songs.append(music)

    return all_songs


def save_music_data(songs):
    """Save collected music information into a CSV file."""

    df = pd.DataFrame(songs)

    # Remove duplicate tracks
    df = df.drop_duplicates(subset="track_id")

    # Create the output directory if it doesn't exist
    import os
    os.makedirs("data/raw", exist_ok=True)

    # Save dataset
    df.to_csv(
        "data/raw/music_data.csv",
        index=False
    )

    print(f"\nSuccessfully saved {len(df)} songs!")

    return df
