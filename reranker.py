from sentence_transformers import CrossEncoder


# 1. Load the reranking model
reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)


# 2. Define a question
question = "What documents are required when applying for a loan?"


# 3. Define candidate document chunks
documents = [
    "Recent bank statements showing salary credits.",

    "Applicants must provide identity proof, address proof "
    "and their latest three salary slips.",

    "The sample personal-loan interest rate starts at 10.5% per annum."
]


# 4. Combine the question with each document
pairs = [
    [question, document]
    for document in documents
]


# 5. Calculate relevance scores
scores = reranker.predict(pairs)


# 6. Display results in ranked order
ranked_results = sorted(
    zip(scores, documents),
    key=lambda item: item[0],
    reverse=True
)


print("\nReranking Results:")

for score, document in ranked_results:

    print("\n----------------------------")
    print(f"Score: {score:.4f}")
    print(f"Document: {document}")