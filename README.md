# PDF Vector Search RAG

A simple **Retrieval-Augmented Generation (RAG) foundation** that
extracts text from a PDF, splits it into chunks, converts the chunks
into embeddings, stores them in ChromaDB, and retrieves the most
relevant chunk for a user's question.

> **Note:** This project currently implements the **retrieval** part of
> RAG. It does not yet send the retrieved context to an LLM to generate
> a final natural-language answer.

## Features

-   Load and validate a PDF file
-   Extract text from all PDF pages
-   Split extracted text into smaller overlapping chunks
-   Generate semantic embeddings using Sentence Transformers
-   Store chunks and embeddings in ChromaDB
-   Perform semantic/vector similarity search
-   Apply a similarity-distance threshold
-   Interactive question-answer retrieval from the terminal
-   Persistent local ChromaDB storage

## Project Workflow

``` text
PDF
 │
 ▼
PyPDF
 │
 ▼
Text Extraction
 │
 ▼
Text Splitting
 │
 ▼
Sentence Transformer
 │
 ▼
Embeddings
 │
 ▼
ChromaDB
 │
 ▼
User Question
 │
 ▼
Query Embedding
 │
 ▼
Vector Similarity Search
 │
 ▼
Nearest Relevant Chunk
```

## Technologies Used

-   **Python**
-   **pypdf** --- PDF text extraction
-   **LangChain Text Splitters** --- text chunking
-   **Sentence Transformers** --- embedding generation
-   **ChromaDB** --- vector database

## Requirements

Python 3.9+ is recommended.

Install the required packages:

``` bash
pip install pypdf
pip install langchain-text-splitters
pip install sentence-transformers
pip install chromadb
```

Or install them together:

``` bash
pip install pypdf langchain-text-splitters sentence-transformers chromadb
```

## How to Run

1.  Clone the repository:

``` bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

2.  Open the project directory:

``` bash
cd <PROJECT_DIRECTORY>
```

3.  Install the dependencies:

``` bash
pip install pypdf langchain-text-splitters sentence-transformers chromadb
```

4.  Run the Python program:

``` bash
python <YOUR_PYTHON_FILE>.py
```

5.  Enter the path of your PDF when prompted:

``` text
Enter the path of your PDF: C:\Users\YourName\Documents\sample.pdf
```

6.  After the PDF is processed, ask questions about its content:

``` text
Ask a question about the PDF (type 'exit' to quit): What is machine learning?
```

7.  Type `exit` to stop the program.

## Example

Suppose the PDF contains information about Artificial Intelligence.

The program first extracts the PDF text:

``` text
Artificial Intelligence is the simulation of human intelligence...
Machine learning is a subset of artificial intelligence...
```

The text is then split into chunks and converted into vectors.

When the user asks:

``` text
What is machine learning?
```

the question is converted into an embedding and compared with the stored
document embeddings.

The closest chunk is returned:

``` text
--- Relevant Information ---
Machine learning is a subset of artificial intelligence...
```

If the closest result is beyond the configured distance threshold, the
program returns:

``` text
Not Found
```

## Configuration

### Chunk Size

The current configuration is:

``` python
chunk_size=500
```

This controls the approximate size of each text chunk.

### Chunk Overlap

``` python
chunk_overlap=50
```

This allows neighboring chunks to share some text and helps preserve
context between chunks.

### Embedding Model

``` python
SentenceTransformer("all-MiniLM-L6-v2")
```

The `all-MiniLM-L6-v2` model generates 384-dimensional sentence
embeddings.

### Retrieval Threshold

``` python
THRESHOLD = 1.8
```

This controls whether the nearest retrieved chunk is considered
relevant.

The appropriate threshold can vary depending on the embedding model,
distance metric, and document collection.

## Project Structure

A simple project structure can look like this:

``` text
PDF-Vector-Search/
│
├── main.py
├── README.md
├── requirements.txt
│
└── chroma_db/
    └── ...
```

### `main.py`

Contains the PDF extraction, text splitting, embedding generation,
ChromaDB storage, and retrieval logic.

### `README.md`

Project documentation and setup instructions.

### `requirements.txt`

Contains the Python dependencies.

### `chroma_db/`

Local persistent storage created by ChromaDB.

> The `chroma_db/` directory can usually be excluded from Git if you do
> not want to commit generated vector data.

## Recommended `requirements.txt`

Create a `requirements.txt` file containing:

``` text
pypdf
langchain-text-splitters
sentence-transformers
chromadb
```

Then install everything with:

``` bash
pip install -r requirements.txt
```

## Important Notes

-   The PDF must contain extractable text. Scanned/image-only PDFs may
    require OCR.
-   The program currently processes one PDF at a time.
-   The existing `pdf_documents` ChromaDB collection is deleted when the
    program starts, so the vector store is rebuilt for each run.
-   Only the nearest chunk is currently retrieved (`n_results=1`).
-   The current system returns retrieved text rather than generating an
    LLM response.

## Future Improvements

Possible next steps:

-   [ ] Add an LLM for final answer generation
-   [ ] Retrieve multiple chunks instead of only one
-   [ ] Support multiple PDFs
-   [ ] Add metadata such as filename and page number
-   [ ] Preserve existing ChromaDB collections
-   [ ] Add a web interface
-   [ ] Add conversation history
-   [ ] Improve relevance scoring and threshold selection
-   [ ] Add OCR support for scanned PDFs
-   [ ] Add citations showing the source page of each answer

## RAG Architecture

The project can be extended into a complete RAG application:

``` text
                 ┌───────────────┐
                 │      PDF      │
                 └───────┬───────┘
                         │
                         ▼
                 ┌───────────────┐
                 │ Text Extract  │
                 └───────┬───────┘
                         │
                         ▼
                 ┌───────────────┐
                 │ Text Chunks   │
                 └───────┬───────┘
                         │
                         ▼
                 ┌───────────────┐
                 │  Embeddings   │
                 └───────┬───────┘
                         │
                         ▼
                 ┌───────────────┐
                 │   ChromaDB    │
                 └───────┬───────┘
                         │
                    Retrieval
                         │
                         ▼
                 ┌───────────────┐
                 │ Relevant      │
                 │ Context       │
                 └───────┬───────┘
                         │
                         ▼
                 ┌───────────────┐
                 │      LLM      │
                 └───────┬───────┘
                         │
                         ▼
                 ┌───────────────┐
                 │ Final Answer  │
                 └───────────────┘
```

## License

This project is available for educational and personal use. Add a
specific license file if you plan to distribute the project publicly.

## Author

**S S**

Built as a practical project for learning:

-   PDF processing
-   Text embeddings
-   Vector databases
-   Semantic search
-   Retrieval-Augmented Generation (RAG)
