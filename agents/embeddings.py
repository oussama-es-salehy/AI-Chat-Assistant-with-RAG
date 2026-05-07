from openai import OpenAI
import os
from dotenv import load_dotenv
import chromadb

load_dotenv()

client = OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.getenv("OPENAI_API_KEY")
)
model = "text-embedding-3-small"


# Initialize ChromaDB client
CHROMA_DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "chroma_db")
chroma_client = chromadb.PersistentClient(path=CHROMA_DB_PATH)


def get_embeddings(text):
    embedding = (
        client.embeddings.create(
            input=[text],
            model=model,
        )
        .data[0]
        .embedding
    )
    return embedding


def get_similar_embeddings(text, limit=5):
    try:
        embedding = get_embeddings(text)
        # Re-fetch collection to avoid stale references after deletion
        collection = chroma_client.get_or_create_collection(name="embeddings")
        results = collection.query(
            query_embeddings=[embedding],
            n_results=limit
        )
        # Chroma returns a list of lists for 'documents'
        return results.get('documents', [[]])[0]
    except Exception as e:
        print(f"[ERROR] Error querying ChromaDB: {e}")
        return []
