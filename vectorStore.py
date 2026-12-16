
import chromadb

from sentence_transformers import SentenceTransformer
from chunking import chunk_text
from main import load_pdfs


# 1. Connect to ChromaDB
client = chromadb.PersistentClient(path="chroma_db")


# 2. Create or access our collection
collection = client.get_or_create_collection(
    name="loan_documents"
)


# 3. Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# 4. Extract PDF documents
documents = load_pdfs()


# 5. Create chunks
all_chunks = []

for document in documents:

    chunks = chunk_text(
        document["text"],
        chunk_size=100,
        overlap=20
    )

    for index, chunk in enumerate(chunks):

        all_chunks.append({
            "text": chunk,
            "source": document["source"],
            "page": document["page"],
            "chunk_id": index
        })


# 6. Prepare data for ChromaDB
texts = [chunk["text"] for chunk in all_chunks]

ids = [
    f"{chunk['source']}_page{chunk['page']}_chunk{chunk['chunk_id']}"
    for chunk in all_chunks
]

metadatas = [
    {
        "source": chunk["source"],
        "page": chunk["page"],
        "chunk_id": chunk["chunk_id"]
    }
    for chunk in all_chunks
]


# 7. Generate embeddings
embeddings = model.encode(texts).tolist()


# 8. Store everything in ChromaDB
collection.upsert(
    ids=ids,
    documents=texts,
    embeddings=embeddings,
    metadatas=metadatas
)


# 9. Display results
print("\nPDF chunks successfully stored!")

print("Total chunks created:", len(all_chunks))
print("Total records in ChromaDB:", collection.count())
