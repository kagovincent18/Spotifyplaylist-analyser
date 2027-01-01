import requests

#API endpoint 
url = "https://itunes.apple.com/search"

#parameters for the API request 
params = {
    "term": "Don Toliver",
    "entity": "song",
    "limit": 10
    }

# send a GET request to the API endpoint with the parameters
response = requests.get(url, params=params)

# check if the request was successful (status code 200)
print("Status Code: ", response.status_code)

# convert the response to JSON format
data = response.json()

# display the number of results returned by the API
print("Number of results: ", data["resultCount"])

#display song info
for song in data["results"]:
    print(
        song["trackName"],
        "-",
        song["artistName"],
        "-",
        song["collectionName"],
    )
