
import chromadb

from sentence_transformers import SentenceTransformer
from sentence_transformers import CrossEncoder
from llm import generate_answer
from context_builder import build_context

# 1. Connect to the existing database
client = chromadb.PersistentClient(path="chroma_db")


# 2. Access our existing collection
collection = client.get_collection(
    name="loan_documents"
)


# 3. Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load the reranking model
reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)

# 4. User question
# questions = [
#     "What documents are required when applying for a loan?",
#     "What is the minimum age for loan applicants?",
#     "What is the starting interest rate?",
#     "What is the loan processing fee?"
# ]

while True:

    question = input("\nAsk a question about your PDF documents (or type 'exit' to quit): ")

    if question.lower() == "exit":
        print("\nExiting the RAG assistant. Goodbye!")
        break

    if not question.strip():
        print("Please enter a question.")
        continue


    # 5. Convert the question into an embedding
    question_embedding = model.encode(question).tolist()


    # 6. Search for the top 5 relevant chunks
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=5
    )


    # Prepare and rerank results for the question

    # documents = results["documents"][question_index]
    # metadatas = results["metadatas"][question_index] #using for citation purpose

    # Retrieve documents for the single question
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    pairs = [
        [question, document]
        for document in documents
    ]

    # Calculate relevance scores
    scores = reranker.predict(pairs)

    # Sort documents by relevance score
    ranked_results = sorted(
        zip(scores, documents, metadatas),
        key=lambda item: item[0],
        reverse=True
    )


    # Build context from the top 3 reranked chunks

    top_results = ranked_results[:3]

    top_documents = []

    for score, document, metadata in top_results:

        source = metadata["source"]
        page = metadata["page"]

        formatted_document = (
            f"[Source: {source}, Page: {page}]\n"
            f"{document}"
        )

        top_documents.append(formatted_document)


    context = build_context(top_documents)
    answer = generate_answer(question, context)

    print("\n===================================")
    print(f"Question: {question}")
    print("\nGenerated Answer:")
    print(answer)

    # Display source citations
    print("\nSources:")

    displayed_sources = set()

    for score, document, metadata in top_results:

        source = metadata["source"]
        page = metadata["page"]

        citation = (source, page)

        if citation not in displayed_sources:
            print(f"- {source}, Page {page}")
            displayed_sources.add(citation)

    # print("\nGenerated Context:")
    # print(context)



# Display reranked results

# for question_index, question in enumerate(questions):

#     print("\n===================================")
#     print(f"User Question: {question}")

#     print("\nTop 3 Reranked Chunks:")

#     for index, (score, document) in enumerate(
#         all_ranked_results[question_index][:3]
#     ):

#         print("\n----------------------------")

#         print(f"Result: {index + 1}")
#         print(f"Relevance Score: {score:.4f}")
#         print(f"Content: {document}")
