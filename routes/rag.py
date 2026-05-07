from flask import Blueprint
from controllers.rag import ingest_pdf_controller

rag_bp = Blueprint("rag", __name__)


@rag_bp.route("/ingest", methods=["POST"])
def ingest_pdf():
    """Endpoint to upload a PDF and trigger RAG ingestion."""
    return ingest_pdf_controller()
