import os
import pandas as pd
import torch
from sentence_transformers import SentenceTransformer

movies = pd.read_pickle("models/movies.pkl")

print(f"Loaded {len(movies)} movies.")

print("Loading model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Generating embeddings...")

embeddings = model.encode(
    movies["text"].tolist(),
    convert_to_tensor=True,
    show_progress_bar=True,
)

os.makedirs("models", exist_ok=True)
torch.save(embeddings, "models/embeddings.pt")
print("Done!")
print("Embeddings saved to models/embeddings.pt")