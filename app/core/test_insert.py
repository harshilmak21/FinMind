import uuid
from datetime import datetime
from decimal import Decimal

from app.core.database import SessionLocal
from app.models import EmailRecord , Transaction

def insert_sample_transaction():
    db = SessionLocal()

    try:

        #Sample email
        email_record = EmailRecord(
            gmail_message_id = f"test-{uuid.uuid4().hex}",
            sender = "noreply@example.com",
            subject = "DEBIT TRANSACTION ALERT",
            body_text = "Sample transaction email",
            processing_status = "processed"
        )

        #Create a transaction linked to that email

        transaction = Transaction(
            email_record = email_record,
            payee="Sample Store",
            amount = Decimal("125.50"),
            currency = "INR",
            channel = "UPI",
            transaction_id = f"TEST-{uuid.uuid4().hex}",
            status = "Success",
            transaction_datetime = datetime.now()
        )

        db.add(email_record)
        db.add(transaction)

        db.commit() #Svae both records in postgreSql

    #retrieving database-generated values
        db.refresh(email_record)
        db.refresh(transaction)

        print("Transaction inserted successfully!")
        print("Email ID:", email_record.id)
        print("Transaction ID:", transaction.id)
        print("Payee:", transaction.payee)
        print("Amount:", transaction.amount)

    except Exception as error:
        db.rollback()
        print("Insertion Failed" , error)

    finally:
        db.close()

if __name__ == "__main__":
    insert_sample_transaction()