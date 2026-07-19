import ast
import os

import pandas as pd
def extract_names(text):
    try:
        items = ast.literal_eval(text)
        return " ".join(item["name"] for item in items)
    except:
        return ""


def extract_cast(text, limit=5):

    try:
        items = ast.literal_eval(text)
        return " ".join(person["name"] for person in items[:limit])
    except:
        return ""


def extract_director(text):
    try:
        crew = ast.literal_eval(text)

        for person in crew:
            if person["job"] == "Director":
                return person["name"]

        return ""
    except:
        return ""



movies = pd.read_csv("data/tmdb_5000_movies.csv")
credits = pd.read_csv("data/tmdb_5000_credits.csv")
print("Loaded datasets.")
movies = movies.merge(credits, on="title")

print("Merged datasets.")

movies = movies[
    [
        "title",
        "overview",
        "genres",
        "keywords",
        "cast",
        "crew",
        "tagline",
        "release_date",
        "vote_average",
        "runtime",
        "popularity",
        "poster_path",
    ]
]
movies.fillna("", inplace=True)

movies["genres"] = movies["genres"].apply(extract_names)
movies["keywords"] = movies["keywords"].apply(extract_names)
movies["cast"] = movies["cast"].apply(extract_cast)
movies["director"] = movies["crew"].apply(extract_director)
movies.drop(columns=["crew"], inplace=True)

movies["text"] = (
    movies["title"]
    + ". "
    + movies["genres"]
    + ". "
    + movies["keywords"]
    + ". "
    + movies["cast"]
    + ". "
    + movies["director"]
    + ". "
    + movies["overview"]
    + ". "
    + movies["tagline"]
)


movies.drop_duplicates(subset="title", inplace=True)


os.makedirs("models", exist_ok=True)

movies.to_pickle("models/movies.pkl")

print("\nDone!")
print(f"Movies processed: {len(movies)}")
print("Saved to models/movies.pkl")