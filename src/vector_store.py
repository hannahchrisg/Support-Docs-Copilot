import os
import chromadb

from extract import extract_text
from chunk import chunk_text
from embed import get_embedding

# Create/Open persistent Chroma database
client = chromadb.PersistentClient(path="../chroma_db")

# Create/Open collection
collection = client.get_or_create_collection(
    name="support_docs"
)

def create_vector_store(pdf_path):
    """
    Extract text page-by-page, chunk it,
    generate embeddings and store in ChromaDB.
    """

    print("Extracting text...")
    pages = extract_text(pdf_path)

    # Clear previous data
    try:
        collection.delete(ids=collection.get()["ids"])
    except:
        pass

    pdf_name = os.path.basename(pdf_path)

    chunk_id = 0

    print("Generating embeddings...")

    for page in pages:

        page_number = page["page"]

        page_text = page["text"]

        chunks = chunk_text(page_text)

        print(f"Page {page_number}: {len(chunks)} chunks")

        for chunk in chunks:

            embedding = get_embedding(chunk)

            collection.add(
                ids=[str(chunk_id)],
                documents=[chunk],
                embeddings=[embedding],
                metadatas=[
                    {
                        "source": pdf_name,
                        "page": page_number
                    }
                ]
            )

            chunk_id += 1

    print("\n✅ Vector Store Created Successfully!")


if __name__ == "__main__":

    create_vector_store("../data/data.pdf")