
from main import load_pdfs


def chunk_text(text, chunk_size=500, overlap=50):

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = words[start:end]

        chunks.append(" ".join(chunk))

        start += chunk_size - overlap

    return chunks


if __name__ == "__main__":

    documents = load_pdfs()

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

    print(f"\nTotal chunks created: {len(all_chunks)}")

    for chunk in all_chunks:

        print("\n----------------------------")
        print(f"Source: {chunk['source']}")
        print(f"Page: {chunk['page']}")
        print(f"Chunk ID: {chunk['chunk_id']}")
        print(chunk["text"])
