import os
from typing import List, Dict
import cv2
import numpy as np
from PIL import Image
import fitz  # PyMuPDF
from langchain_text_splitters import RecursiveCharacterTextSplitter
from openai import OpenAI
from dotenv import load_dotenv
import io
import base64

load_dotenv()

# Initialize OpenAI client for GitHub Models
client = OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.getenv("OPENAI_API_KEY")
)
model = "gpt-4o"


# RecursiveCharacterTextSplitter splits long texts into smaller overlapping chunks.
splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50,
)


def pdf_to_text(pdf_path: str) -> List[Dict]:
    """Extract text from PDF using GPT-4o OCR"""
    if not os.path.exists(pdf_path):
        print(f"[ERROR] PDF file not found: {pdf_path}")
        return []

    try:
        doc = fitz.open(pdf_path)
    except Exception as e:
        print(f"[ERROR] Could not open PDF: {e}")
        return []
        
    results = []

    for page_num in range(len(doc)):
        print(f"Processing page {page_num + 1}/{len(doc)}...")
        
        try:
            page = doc.load_page(page_num)
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # Scale up for better OCR
            img_bytes = pix.tobytes("png")
            image = Image.open(io.BytesIO(img_bytes))
            image = np.array(image)
            image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            _, thresh = cv2.threshold(image, 150, 255, cv2.THRESH_BINARY)
            image = Image.fromarray(thresh)

            # Convert PIL Image to bytes then base64 for OpenAI
            img_byte_arr = io.BytesIO()
            image.save(img_byte_arr, format="PNG")
            img_bytes = img_byte_arr.getvalue()
            base64_image = base64.b64encode(img_bytes).decode('utf-8')

            # Use GPT-4o to extract text
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": "Extract all the text from this image. Return only the extracted text, no additional commentary."},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/png;base64,{base64_image}"
                                },
                            },
                        ],
                    }
                ],
                max_tokens=4096,
            )
            text = response.choices[0].message.content
            print(f"[OK] Page {page_num + 1} extracted successfully")
        except Exception as e:
            print(f"[ERROR] Error processing page {page_num + 1}: {e}")
            text = ""

        results.append({"page": page_num + 1, "text": text})

    return results


def process_pdf(pdf_path: str) -> None:
    results = pdf_to_text(pdf_path)
    documents = []
    if not results:
        return []
        
    for result in results:
        page = result["page"]
        text = result["text"]
        if not text:
            continue
            
        chunks = splitter.split_text(text)
        for i, chunk in enumerate(chunks):
            doc_id = f"p-{page}-chunk-{i}"
            documents.append(
                {
                    "page_content": chunk,
                    "metadata": {"page": page, "chunk_index": i, "chunk_id": doc_id},
                    "id": doc_id,
                }
            )
    return documents
