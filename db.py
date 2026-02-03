import psycopg2
from datetime import datetime
from models import DocumentExtraction
from config import DATABASE_URL


def get_connection():
    return psycopg2.connect(DATABASE_URL)

def insert_document(
    data: DocumentExtraction,
    doc_id: str,
    customer_id: str,
    doc_type: str,
):
    conn = get_connection()
    cur = conn.cursor()

    # Header table name
    header_table = f"{doc_type}_header_dtls"
    items_table = f"{doc_type}_list_items"

    cur.execute(
        f"""
        INSERT INTO {header_table}
        (doc_id, customer_id, start_date, end_date, amount, payment_terms, billing_address, customer_signature)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING id
        """,
        (
            doc_id,
            customer_id,
            datetime.strptime(data.start_date, "%m-%d-%Y").date(),
            datetime.strptime(data.end_date, "%m-%d-%Y").date(),
            data.amount,
            data.payment_terms,
            data.billing_address,
            data.customer_signature,
        ),
    )
    header_id = cur.fetchone()[0]

    for item in data.items:
        cur.execute(
            f"""
            INSERT INTO {items_table}
            (header_id, product_name, quantity, price, total_amount, special_terms_burst, special_terms_tam)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """,
            (
                header_id,
                item.product_name,
                item.quantity,
                item.price,
                item.total_amount,
                item.special_terms_burst,
                item.special_terms_tam,
            ),
        )

    conn.commit()
    cur.close()
    conn.close()
