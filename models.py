from pydantic import BaseModel
from typing import List, Optional

class Item(BaseModel):
    product_name: str
    quantity: int
    price: float
    total_amount: float
    special_terms_burst: Optional[str] = None
    special_terms_tam: Optional[bool] = None


class DocumentExtraction(BaseModel):
    start_date: str      # mm-dd-yyyy
    end_date: str        # mm-dd-yyyy
    amount: float
    payment_terms: str   # "Net xx"
    billing_address: str
    customer_signature: bool
    items: List[Item]
