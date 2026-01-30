from gensim.models import Word2Vec
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Sample sentences
sentences = [
    ["i", "love", "nlp"],
    ["nlp", "is", "fun"],
    ["i", "enjoy", "learning", "ai"],
    ["ai", "and", "nlp", "are", "related"],
    ["deep", "learning", "is", "part", "of", "ai"]
]

# Train Word2Vec model
model = Word2Vec(sentences, vector_size=50, window=2, min_count=1, workers=4)

# Get word vectors
print("Vector for 'nlp':\n", model.wv["nlp"])

# Most similar words
print("\nWords similar to 'ai':")
similar_words = model.wv.most_similar("ai")
for word, score in similar_words:
    print(f"{word} : {score:.3f}")

# Cosine similarity example
vec1 = model.wv["ai"].reshape(1, -1)
vec2 = model.wv["nlp"].reshape(1, -1)

similarity = cosine_similarity(vec1, vec2)
print("\nSimilarity between 'ai' and 'nlp':", similarity[0][0])
