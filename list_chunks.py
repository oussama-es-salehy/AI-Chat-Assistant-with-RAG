import chromadb
import os

# Initialize ChromaDB client
chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_or_create_collection(name="embeddings")

def list_all_chunks():
    # Get all items from the collection
    results = collection.get()
    
    ids = results.get('ids', [])
    documents = results.get('documents', [])
    metadatas = results.get('metadatas', [])
    
    if not ids:
        print("The database is empty.")
        return

    print(f"--- Found {len(ids)} chunks in the database ---\n")
    
    for i in range(len(ids)):
        print(f"ID: {ids[i]}")
        print(f"Page: {metadatas[i].get('page', 'N/A')}")
        print(f"Content: {documents[i][:200]}...") # Print first 200 chars
        print("-" * 50)

if __name__ == "__main__":
    list_all_chunks()
