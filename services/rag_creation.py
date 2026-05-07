import chromadb
import os
from dotenv import load_dotenv
from services.chunks import process_pdf
from openai import OpenAI

load_dotenv()

# ChromaDB persistent path
CHROMA_DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "chroma_db")

# Initialize OpenAI client for embeddings
client = OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.getenv("OPENAI_API_KEY")
)
EMBEDDING_MODEL = "text-embedding-3-small"


def get_chroma_client():
    """Get a ChromaDB persistent client instance."""
    return chromadb.PersistentClient(path=CHROMA_DB_PATH)


def clear_chromadb():
    """Delete the existing embeddings collection from ChromaDB."""
    chroma_client = get_chroma_client()
    try:
        chroma_client.delete_collection(name="embeddings")
        print("[OK] Cleared existing ChromaDB collection.")
    except Exception:
        print("[INFO] No existing collection to clear.")


def index_pdf(pdf_path):
    """
    Process a PDF file and index its content into ChromaDB.
    
    Args:
        pdf_path: Path to the PDF file to index.
        
    Returns:
        dict with 'success' (bool), 'chunks_indexed' (int), and 'error' (str or None).
    """
    try:
        documents = process_pdf(pdf_path)

        if not documents:
            return {"success": False, "chunks_indexed": 0, "error": "No documents extracted from PDF."}

        chroma_client = get_chroma_client()
        collection = chroma_client.get_or_create_collection(name="embeddings")

        ids = []
        metadatas = []
        contents = []
        embeddings = []

        print(f"Generating embeddings for {len(documents)} chunks...")
        for document in documents:
            embedding = (
                client.embeddings.create(
                    input=[document["page_content"]],
                    model=EMBEDDING_MODEL,
                )
                .data[0]
                .embedding
            )
            ids.append(str(document["id"]))
            metadatas.append(document["metadata"])
            contents.append(document["page_content"])
            embeddings.append(embedding)

        print(f"Adding {len(ids)} records to ChromaDB...")
        collection.add(
            ids=ids,
            embeddings=embeddings,
            metadatas=metadatas,
            documents=contents,
        )
        print(f"[OK] Ingestion completed: {len(ids)} chunks indexed.")
        return {"success": True, "chunks_indexed": len(ids), "error": None}

    except Exception as e:
        print(f"[ERROR] Ingestion failed: {e}")
        return {"success": False, "chunks_indexed": 0, "error": str(e)}


def ingest_pdf_full_pipeline(pdf_path):
    """
    Full RAG pipeline: clear ChromaDB, then index the new PDF.
    
    Args:
        pdf_path: Path to the PDF file.
        
    Returns:
        dict with ingestion result.
    """
    clear_chromadb()
    return index_pdf(pdf_path)


# Allow running as standalone script for manual ingestion
if __name__ == "__main__":
    import sys
    
    pdf_file = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "AI.pdf"
    )
    
    if not os.path.exists(pdf_file):
        print(f"[ERROR] PDF file not found: {pdf_file}")
        sys.exit(1)
    
    result = ingest_pdf_full_pipeline(pdf_file)
    print(f"Result: {result}")
