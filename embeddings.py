
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load our embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


sentences = [
    "How can I apply for a personal loan?",
    "What is the procedure to get a personal loan?",
    "What is the capital of India?"
]


# Convert sentences into embeddings
embeddings = model.encode(sentences)


# Display results
for index, embedding in enumerate(embeddings):

    print(f"\nSentence {index + 1}: {sentences[index]}")

    print(f"Vector dimensions: {len(embedding)}")

    print(f"First 5 values: {embedding[:5]}")

similarity_matrix = cosine_similarity(embeddings)

print("\nSimilarity Matrix:")

print(similarity_matrix)