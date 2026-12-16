# RAG PDF Assistant

A Retrieval-Augmented Generation (RAG) application that allows users to ask questions about PDF documents and receive AI-generated answers based on the information contained in those documents.

The application uses **ChromaDB** for vector storage, **Sentence Transformers** for embeddings, a **Cross-Encoder** for reranking, and **Google Gemini** for answer generation.

## Features

- **PDF Ingestion:** Extracts text from PDF documents using PyPDF.
- **Text Chunking:** Splits extracted text into smaller chunks with overlapping content.
- **Embeddings:** Converts document chunks into numerical vectors using Sentence Transformers.
- **Vector Database:** Stores document embeddings and metadata in ChromaDB.
- **Semantic Search:** Retrieves relevant document chunks based on the user's question.
- **Reranking:** Uses a Cross-Encoder to improve the relevance of retrieved results.
- **AI-Powered Answers:** Generates contextual answers using the Gemini API.
- **Source Citations:** Displays the source PDF filename and page number.
- **Interactive Interface:** Allows users to ask multiple questions through the terminal without restarting the application.

## Architecture

The application follows this RAG pipeline:

```text
PDF Documents
     |
     v
PDF Ingestion (PyPDF)
     |
     v
Text Chunking
     |
     v
Embedding Generation
(Sentence Transformers)
     |
     v
Vector Storage (ChromaDB)
     |
     v
User Question
     |
     v
Question Embedding
     |
     v
Semantic Search
     |
     v
Cross-Encoder Reranking
     |
     v
Context Building
     |
     v
Google Gemini API
     |
     v
Generated Answer
     |
     v
Source Citations
```

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyPDF | PDF text extraction |
| Sentence Transformers | Text embedding generation |
| ChromaDB | Vector database |
| Cross-Encoder | Document reranking |
| Google Gemini API | LLM-based answer generation |
| python-dotenv | Environment variable management |

## Project Structure

```text
rag-pdf-assistant/
│
├── main.py              # Extracts text from PDF documents
├── chunking.py            # Splits extracted text into chunks
├── embeddings.py          # Generates text embeddings
├── vector_store.py        # Stores embeddings in ChromaDB
├── context_builder.py     # Builds context from retrieved chunks
├── llm.py                 # Gemini API integration
├── llm_test.py            # Tests Gemini API connectivity
├── search.py              # Main interactive RAG application
│
├── loan_policy.pdf        # Sample loan policy document
├── employee_guidelines.pdf
├── interest_rates.pdf
│
├── chroma_db/             # Persistent vector database (generated)
├── .env                   # API keys (not committed)
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/debjitroy-sfspl/rag_sample_project.git

cd rag-pdf-assistant
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it:

**Linux / macOS:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Obtain an API key through [Google AI Studio](https://aistudio.google.com/).

**Important:** Never commit your `.env` file or expose your API key publicly.

### 5. Add PDF documents

Place your PDF documents in the input directory configured in `main.py`.

The project includes sample documents covering loan policies, employee guidelines and interest rates.

### 6. Generate the vector database

Run:

```bash
python vector_store.py
```

This executes the document-processing and vector-storage workflow, based on the configured PDF input location.

### 7. Start the RAG assistant

```bash
python search.py
```

You can now enter questions directly into the terminal.

Type `exit` to terminate the application.

## Example Usage

```text
Ask a question about your PDF documents:
What documents are required when applying for a loan?

===================================
Question: What documents are required when applying for a loan?

Generated Answer:

Applicants must provide identity proof and address proof.
Salaried applicants must also provide their latest three
salary slips.

Sources:
- loan_policy.pdf, Page 1

Ask a question about your PDF documents:
```

*Example output is illustrative. Actual answers depend on the contents of the indexed PDFs.*

## How RAG Works in This Project

1. **Retrieval:** The user's question is converted into an embedding and compared against stored document embeddings in ChromaDB.
2. **Reranking:** The retrieved chunks are evaluated using a Cross-Encoder and sorted by relevance.
3. **Context Building:** The top three relevant chunks are combined into a context.
4. **Generation:** The question and context are passed to Google Gemini.
5. **Citation:** The application displays the source PDF filenames and page numbers associated with the retrieved chunks.

## Environment and Security

The following files and directories should not be committed:

- `.env`
- `.venv/`
- `chroma_db/`
- `__pycache__/`
- `*.pyc`

Make sure these are included in `.gitignore`.

## Limitations

- Answer quality depends on the quality of the PDF text extraction and retrieval.
- Scanned PDFs may require OCR before text can be extracted.
- Gemini API usage is subject to applicable rate limits and quotas.
- The assistant is designed to answer using retrieved document context and may not answer questions when relevant information is unavailable.

## Future Improvements

- Develop a web-based interface using FastAPI.
- Support additional document formats.
- Add OCR support for scanned PDFs.
- Improve retrieval using hybrid search.
- Add conversation history and multi-turn question answering.
- Implement more advanced evaluation of retrieval and answer quality.

## Author

**Debjit Singha Roy**

GitHub: [debjitroy-sfspl](https://github.com/debjitroy-sfspl)