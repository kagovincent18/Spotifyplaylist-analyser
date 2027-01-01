import requests

def search_music(artist_name, limit=10):
    # API endpoint 
    url = "https://itunes.apple.com/search"

    # parameters for the API request 
    params = {
        "term": artist_name,
        "entity": "song",
        "limit": limit
    }

    try:
        #send an API request
        response = requests.get(
            url,
            params=params,
            timeout=15  # set a timeout for the request
        )
        response.raise_for_status()  # raise an error for bad responses

        data= response.json()  # parse the JSON response
        print("Total results:", data["resultCount"])

        songs =data["results"]  # extract the list of songs from the response

        return songs  # return the list of songs

    except requests.exceptions.RequestException as error:
        print(f"An error occurred: {error}")
        return []  # return an empty list in case of an error



songs = search_music("Wakadinali", limit=5) 
if not songs:
    print("No songs found or an error occurred.")

else:
    for song in songs:
        print(
            "Song:", song.get("trackName"),
            "Artist:", song.get("artistName"),
            "Album:", song.get("collectionName"),
            
        )
