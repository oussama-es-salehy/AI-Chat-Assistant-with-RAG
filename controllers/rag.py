import os
import tempfile
from flask import request, jsonify
from services.rag_creation import ingest_pdf_full_pipeline


UPLOAD_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "uploads")


def ingest_pdf_controller():
    """
    Controller for PDF ingestion endpoint.
    Accepts a PDF file via multipart form upload,
    clears ChromaDB, and indexes the new PDF content.
    """
    # Ensure uploads directory exists
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    # API Key check (optional but recommended)
    api_key = os.getenv("RAG_API_KEY")
    client_key = request.headers.get("X-API-Key")
    if api_key and client_key != api_key:
        return jsonify({
            "status": "error",
            "message": "Unauthorized. Invalid API Key.",
            "code": 401,
        }), 401

    # Check if file is present in request
    if "file" not in request.files:
        return jsonify({
            "status": "error",
            "message": "No file provided. Send a PDF file with key 'file'.",
            "code": 400,
        }), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({
            "status": "error",
            "message": "Empty filename.",
            "code": 400,
        }), 400

    # Validate PDF extension
    if not file.filename.lower().endswith(".pdf"):
        return jsonify({
            "status": "error",
            "message": "Only PDF files are accepted.",
            "code": 400,
        }), 400

    try:
        # Save uploaded file
        filename = file.filename
        filepath = os.path.join(UPLOAD_DIR, filename)
        file.save(filepath)
        print(f"[INFO] PDF saved: {filepath}")

        # Run full RAG pipeline (clear + index)
        result = ingest_pdf_full_pipeline(filepath)

        if result["success"]:
            return jsonify({
                "status": "success",
                "message": f"PDF indexed successfully. {result['chunks_indexed']} chunks created.",
                "chunks_indexed": result["chunks_indexed"],
                "code": 200,
            }), 200
        else:
            return jsonify({
                "status": "error",
                "message": f"Ingestion failed: {result['error']}",
                "code": 500,
            }), 500

    except Exception as e:
        print(f"[ERROR] Ingestion controller error: {e}")
        return jsonify({
            "status": "error",
            "message": str(e),
            "code": 500,
        }), 500
