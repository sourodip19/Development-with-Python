import numpy as np
from sentence_transformers import SentenceTransformer

# Load the embedding model (outputs 384-dimensional vectors)
model = SentenceTransformer("all-MiniLM-L6-v2")


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


t1 = "There are 24 paid leaves"
t2 = "I love vacation"

v1 = model.encode(t1)
v2 = model.encode(t2)

print(f"Similarity score: {cosine_similarity(v1, v2):.4f}")
