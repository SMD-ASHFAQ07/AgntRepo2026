from pypdf import PdfReader
import os

# STEP 1: Ask user for PDF
pdf_path = input("Enter the path of your PDF: ").strip().strip('"')

# Check if the file exists
if not os.path.isfile(pdf_path):
    print("Error: PDF file not found.")
    exit()

# Check that it is a PDF
if not pdf_path.lower().endswith(".pdf"):
    print("Error: Please provide a PDF file.")
    exit()

# Load PDF
reader = PdfReader(pdf_path)

text = ""

for page in reader.pages:
    page_text = page.extract_text()

    if page_text:
        text += page_text + "\n"

print("\nPDF loaded successfully!")
print("File:", os.path.basename(pdf_path))
print("Number of pages:", len(reader.pages))

print("\n--- Extracted Text ---")
print(text[:3000])


# STEP 2: Text Splitting

from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_text(text)

print("\nText splitting completed!")
print("Number of chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\n--- Chunk {i + 1} ---")
    print(chunk)

# STEP 3: Create Embeddings

from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = embedding_model.encode(chunks)

print("\nEmbeddings created successfully!")
print("Number of embeddings:", len(embeddings))
print("Embedding size:", len(embeddings[0]))

# STEP 4: Create Vector Store
# STEP 4: Create Fresh Vector Store

import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

# Delete old collection if it exists
try:
    client.delete_collection("pdf_documents")
    print("Old vector store deleted.")
except Exception:
    pass

# Create a fresh collection
collection = client.create_collection(
    name="pdf_documents"
)

# Store the chunks and embeddings
for i, chunk in enumerate(chunks):
    collection.add(
        ids=[str(i)],
        documents=[chunk],
        embeddings=[embeddings[i].tolist()]
    )

print("\nVector store created successfully!")
print("Number of documents stored:", collection.count())


# STEP 5: Interactive Vector Retrieval

# STEP 5: Interactive Vector Retrieval

# STEP 5: Nearest Chunk Retrieval

# STEP 5: Nearest Chunk Retrieval
# STEP 5: Nearest Chunk Retrieval

THRESHOLD = 1.8

while True:

    query = input(
        "\nAsk a question about the PDF (type 'exit' to quit): "
    ).strip()

    if query.lower() == "exit":
        print("Exiting...")
        break

    # Convert question to embedding
    query_embedding = embedding_model.encode(query).tolist()

    # Get only the nearest chunk
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=1,
        include=["documents", "distances"]
    )

    nearest_chunk = results["documents"][0][0]
    distance = results["distances"][0][0]

    print(f"\nSimilarity distance: {distance:.4f}")

    # Check whether the nearest chunk is relevant
    if distance > THRESHOLD:
        print("\nNot Found")
    else:
        print("\n--- Relevant Information ---")
        print(nearest_chunk)