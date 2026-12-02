import chromadb
from sentence_transformers import SentenceTransformer
import os


# Load the sentence transformer model
model = SentenceTransformer("all-MiniLM-L6-v2")


def split_text(text, chunk_size=500, overlap=50):
    """
    Split extracted text into smaller chunks.
    """

    words = text.split()
    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def create_vector_database(documents, db_path="data/chroma_db"):
    """
    Generate embeddings and store them in ChromaDB.
    """

    os.makedirs(db_path, exist_ok=True)

    client = chromadb.PersistentClient(path=db_path)

    collection = client.get_or_create_collection(
        name="electronics_books"
    )

    all_chunks = []
    all_metadata = []
    all_ids = []

    for document in documents:

        filename = document["filename"]
        text = document["text"]

        chunks = split_text(text)

        for index, chunk in enumerate(chunks):

            all_chunks.append(chunk)

            all_metadata.append({
                "filename": filename,
                "chunk_index": index
            })

            all_ids.append(f"{filename}_{index}")

    if all_chunks:

        embeddings = model.encode(
            all_chunks,
            show_progress_bar=True
        ).tolist()

        collection.upsert(
            ids=all_ids,
            documents=all_chunks,
            embeddings=embeddings,
            metadatas=all_metadata
        )

        print("Embeddings generated successfully!")
        print("Stored chunks:", len(all_chunks))

    else:
        print("No text available to generate embeddings.")

    return collection