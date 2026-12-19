
from decimal import Decimal
from datetime import datetime

from app.ingestion.database_saver import save_transaction


transaction_data = {
    "payee": "Sample Store",
    "amount": Decimal("125.50"),
    "currency": "INR",
    "channel": "UPI",
    "transaction_id": "TEST-SAVER-001",
    "status": "Success",
    "transaction_datetime": datetime.now()
}


# First insertion
result = save_transaction(
    gmail_message_id="test-gmail-saver-001",
    sender="noreply@example.com",
    subject="DEBIT TRANSACTION ALERT",
    body_text="Sample transaction email",
    transaction_data=transaction_data
)

print("First attempt:", result)


# Second insertion with exactly the same transaction
result = save_transaction(
    gmail_message_id="test-gmail-saver-001",
    sender="noreply@example.com",
    subject="DEBIT TRANSACTION ALERT",
    body_text="Sample transaction email",
    transaction_data=transaction_data
)

print("Second attempt:", result)
