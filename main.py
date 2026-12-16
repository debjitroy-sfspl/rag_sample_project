
from pathlib import Path
from pypdf import PdfReader


# Directory containing our PDF documents
DOCUMENTS_DIR = Path("documents")


def load_pdfs():
    documents = []

    # Find all PDF files inside documents/
    for pdf_path in DOCUMENTS_DIR.glob("*.pdf"):

        print(f"Reading: {pdf_path.name}")

        # Open the PDF
        reader = PdfReader(pdf_path)

        # Extract text page by page
        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text()

            if text and text.strip():

                documents.append({
                    "text": text,
                    "source": pdf_path.name,
                    "page": page_number
                })

    return documents


if __name__ == "__main__":

    documents = load_pdfs()

    print(f"\nTotal pages extracted: {len(documents)}")

    for document in documents:
        print("\n----------------------------")
        print(f"Source: {document['source']}")
        print(f"Page: {document['page']}")
        print(document["text"])
