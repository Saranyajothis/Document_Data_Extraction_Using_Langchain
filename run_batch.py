import os
from config import INPUT_FOLDER
from extractor import try_gemini
from models import DocumentExtraction
from db import insert_document


def pdf_to_text(pdf_path: str) -> str:
    import fitz  # PyMuPDF

    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text


def detect_doc_type(text: str) -> str:
    text_lower = text.lower()
    if "order form" in text_lower:
        return "order_form"
    elif "purchase order" in text_lower:
        return "purchase_order"
    elif "master service agreement" in text_lower:
        return "msa"
    elif "tax certificate" in text_lower:
        return "tax_certificate"
    return "order_form"


def infer_customer(file_path: str) -> str:
    dirname = os.path.basename(os.path.dirname(file_path))
    if "customer_A" in dirname:
        return "customer_A"
    if "customer_B" in dirname:
        return "customer_B"
    return "customer_A"


def process_all_docs():
    for root, _, files in os.walk(INPUT_FOLDER):
        for fname in files:
            if not fname.lower().endswith((".pdf", ".jpg", ".png")):
                continue

            file_path = os.path.join(root, fname)
            print(f"Processing: {file_path}")

            text = pdf_to_text(file_path)
            doc_type = detect_doc_type(text)
            customer_id = infer_customer(file_path)

            try:
                extraction: DocumentExtraction = try_gemini(text, doc_type=doc_type)
                insert_document(
                    data=extraction,
                    doc_id=file_path,
                    customer_id=customer_id,
                    doc_type=doc_type,
                )
                print(f"✓ Stored {file_path} ({doc_type})")
            except Exception as e:
                print(f"✗ Failed {file_path} ({doc_type}): {e}")


if __name__ == "__main__":
    process_all_docs()
