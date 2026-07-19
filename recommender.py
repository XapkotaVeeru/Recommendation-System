import pandas as pd
import torch
from sentence_transformers import SentenceTransformer, util


movies = pd.read_pickle("models/movies.pkl")
embeddings = torch.load("models/embeddings.pt")


model = SentenceTransformer("all-MiniLM-L6-v2")


def recommend(query, top_k=5):

    query_embedding = model.encode(
        query,
        convert_to_tensor=True
    )

    scores = util.cos_sim(query_embedding, embeddings)[0]

    top_results = torch.topk(scores, k=top_k)

    recommendations = []

    for score, index in zip(top_results.values, top_results.indices):

        movie = movies.iloc[index.item()]

        recommendations.append(
            {
                "title": movie["title"],
                "overview": movie["overview"],
                "rating": movie["vote_average"],
                "release_date": movie["release_date"],
                "popularity": movie["popularity"],
                "score": round(score.item(), 3),
            }
        )

    return recommendations



if __name__ == "__main__":

    query = "I want a funny action movie"

    results = recommend(query)

    for movie in results:
        print(movie)