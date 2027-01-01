# 🎵 Spotify Playlist Analyzer

### A Python Data Science Project | Learning by Building

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557c)
![Status](https://img.shields.io/badge/Project-In%20Progress-orange)
![Learning](https://img.shields.io/badge/Learning-Day%201--5-brightgreen)

## 📌 About the Project

Spotify Playlist Analyzer is a beginner-friendly data science project built with Python.

The goal is to explore how music data can be collected, cleaned, analysed, and visualised using real-world music metadata.

I'm building this project step by step to strengthen my understanding of:

- Python programming
- Working with REST APIs
- Data collection and manipulation
- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- Data visualisation
- Git and GitHub version control

This project follows a hands-on learning approach, with every development milestone documented and committed to GitHub.

**Data source:** Apple iTunes Search API. The project currently uses iTunes music metadata rather than a live Spotify API connection.

---

## 🎯 Project Objectives

1. Retrieve music information from a real-world API.
2. Collect songs from different artists.
3. Organise music metadata into structured datasets.
4. Clean and prepare the collected data for analysis.
5. Explore patterns in song durations and artist representation.
6. Create meaningful data visualisations.
7. Build a foundation for future music recommendation features.

---

## 🛠️ Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | API communication |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualisation |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Project hosting and documentation |
| Linux | Development operating system |

---

## 📁 Project Structure

```text
spotify-playlist-analyzer/
│
├── data/
│   ├── raw/
│   │   └── music_data.csv
│   │
│   └── processed/
│       └── clean_music_data.csv
│
├── src/
│   ├── main.py
│   ├── api.py
│   ├── data_loader.py
│   ├── inspect_data.py
│   ├── clean_data.py
│   ├── analyser.py
│   └── visualizer.py
│
├── visualizations/
│   ├── song_duration_distribution.png
│   └── top_10_artists.png
│
├── env/
|  ├── requirements.txt
|  ├── .gitignore
|  ├── README.md
```

*Note: The project structure will evolve as more features are developed. Some planned files may not yet exist.*

---

# 📚 Development Journey

## Day 1: Introduction to APIs

**Objective:** Understand how applications communicate with external services and retrieve information.

### Concepts learned

- What an API is.
- REST API fundamentals.
- HTTP methods: GET, POST, PUT and DELETE.
- JSON data format.
- API endpoints and parameters.
- Sending HTTP requests using Python.

### Practical implementation

Connected Python to the iTunes Search API and retrieved music information.

Example:

```python
import requests

url = "https://itunes.apple.com/search"

params = {
    "term": "Don Toliver",
    "entity": "song",
    "limit": 5
}

response = requests.get(url, params=params)

data = response.json()

print(data)
```

**Outcome:** Successfully retrieved real music metadata through an external API.

---

## Day 2: API Parameters and JSON Handling

**Objective:** Build reusable functions for searching music and extracting useful information.

### Concepts learned

- Python functions.
- API query parameters.
- JSON dictionaries and lists.
- Exception handling.
- HTTP response validation.
- Extracting specific fields from API responses.

### Practical implementation

Developed a reusable music search function:

```python
def search_music(artist_name, limit=10):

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

        print(f"An error occurred: {error}")

        return []
```

**Outcome:** Created a reusable function that retrieves music information and handles request errors.

---

## Day 3: Data Collection and Storage

**Objective:** Collect music metadata from multiple artists and store it in a structured format.

### Artists explored

- Don Toliver
- Travis Scott
- Metro Boomin
- Wakadinali
- Mauru Gwash

### Concepts learned

- Iterating through multiple artists.
- Collecting API responses.
- Creating structured Python dictionaries.
- Working with Pandas DataFrames.
- Exporting datasets to CSV.
- Removing duplicate records.

### Data collected

The dataset contains:

| Feature | Description |
|---|---|
| track_name | Song title |
| artist_name | Artist name |
| album_name | Album name |
| duration_ms | Song duration in milliseconds |
| track_price | Track price returned by the API |
| track_id | Unique track identifier |

**Outcome:** Collected and stored music metadata in:

`data/raw/music_data.csv`

---

## Day 4: Data Cleaning and Preprocessing

**Objective:** Inspect the raw dataset, identify potential data quality problems, and prepare it for analysis.

### Concepts learned

- Reading CSV files using Pandas.
- Understanding DataFrame structure.
- Identifying missing values.
- Detecting duplicate records.
- Understanding data types.
- Handling missing information.
- Feature creation and transformation.

### Pandas operations used

```python
df = pd.read_csv("data/raw/music_data.csv")

df.head()

df.info()

df.shape

df.isnull().sum()

df.drop_duplicates(subset="track_id")

df.describe()
```

### Feature engineering

Converted song duration from milliseconds to minutes:

```python
df["duration_minutes"] = (
    df["duration_ms"] / 60000
).round(2)
```

### Output

Created the processed dataset:

`data/processed/clean_music_data.csv`

**Outcome:** Prepared a structured seven-column dataset for exploratory data analysis.

---

## Day 5: Exploratory Data Analysis (EDA)

**Objective:** Discover patterns and insights from the collected music dataset.

### Concepts learned

- Descriptive statistics.
- Mean, median, minimum and maximum.
- Standard deviation.
- Sorting DataFrames.
- Grouping and counting records.
- Identifying extreme values.
- Data visualisation with Matplotlib.

### Analysis performed

**1. Song duration statistics**

| Metric | Result |
|---|---:|
| Total songs | 42 |
| Average duration | 3.50 minutes |
| Shortest duration | 2.12 minutes |
| Longest duration | 5.32 minutes |
| Median duration | 3.43 minutes |

**2. Artist representation**

| Artist | Songs |
|---|---:|
| Don Toliver | 7 |
| Travis Scott | 7 |
| SZA | 2 |
| Wakadinali | 2 |

**3. Five longest songs**

| Song | Artist | Duration |
|---|---|---:|
| Hummingbird | Metro Boomin & James Blake | 5.32 min |
| SICKO MODE | Travis Scott | 5.21 min |
| Uhh Uhh | Matata & Wakadinali | 4.98 min |
| TRANSACTION STORY | Sir Bwoy | 4.92 min |
| DELRESTO (ECHOES) | Travis Scott | 4.57 min |

### Visualisations

The project includes plans for two main visualisations:

- Song duration distribution histogram.
- Top 10 artists bar chart.

Generated charts are stored in the `visualizations/` directory.

---

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/spotify-playlist-analyzer.git
```

### 2. Enter the project directory

```bash
cd spotify-playlist-analyzer
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the environment

For Linux users using Fish shell:

```fish
source .venv/bin/activate.fish
```

For Bash:

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the project

Collect music data:

```bash
python src/main.py
```

Inspect the dataset:

```bash
python src/inspect_data.py
```

Clean the dataset:

```bash
python src/clean_data.py
```

Analyse music data:

```bash
python src/analyser.py
```

Generate visualisations:

```bash
python src/visualizer.py
```

---

## 📈 Future Development

This project is still under development.

Planned features include:

- [ ] More comprehensive music data collection.
- [ ] Improved artist and collaboration analysis.
- [ ] Interactive data visualisations.
- [ ] Music similarity analysis.
- [ ] Content-based music recommendation system.
- [ ] Search functionality for related songs.
- [ ] A simple user interface for music discovery.

---

## 🧠 What I'm Learning

I'm using this project to understand the complete data science workflow:

**Data Collection → Data Cleaning → Exploratory Data Analysis → Visualisation → Machine Learning**

Rather than just studying theory, I'm applying each concept through practical implementation and documenting my progress.

---

## 👨‍💻 Author

**Vincent Mwangi**

Computer Science Student | Aspiring AI/ML Engineer | Data Science Enthusiast

- GitHub: [@kagovincent18](https://github.com/kagovincent18)

---

## ⭐ Project Status

**Currently completed:** Days 1–5 of the learning journey.

**Next milestone:** Day 6 – Music Similarity and Recommendation System.

If you find this project interesting, feel free to explore the repository and follow its development.

*Built with Python, curiosity, and a lot of music. 🎧*
