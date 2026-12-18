from dataclasses import dataclass
from datetime import datetime


@dataclass
class Invoice:
    invoice_id: int
    customer_name: str
    amount: float
    invoice_date: datetime
