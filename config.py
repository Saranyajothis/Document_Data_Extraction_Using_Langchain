# config.py

import os

# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# DATABASE_URL = os.getenv("DATABASE_URL")

INPUT_FOLDER = "./input_docs"   # folder with your PDFs/images

DOC_TYPES = [
    "order_form",
    "purchase_order",
    "msa",
    "tax_certificate",
]

CUSTOMER_DEFINITIONS = {
    "customer_A": {
        "order_form": {
            "fields": [
                "start_date",
                "end_date",
                "amount",
                "payment_terms",
                "billing_address",
                "customer_signature",
                "items",
            ],
            "format_rules": {
                "start_date": "mm-dd-yyyy",
                "end_date": "mm-dd-yyyy",
                "payment_terms": "Net xx",
            },
        },
    },
    "customer_B": {
        "order_form": {
            "fields": [
                "start_date",
                "end_date",
                "amount",
                "payment_terms",
                "billing_address",
                "customer_signature",
                "items",
            ],
            "format_rules": {
                "start_date": "mm-dd-yyyy",
                "end_date": "mm-dd-yyyy",
                "payment_terms": "Net xx",
            },
        },
    },
}
