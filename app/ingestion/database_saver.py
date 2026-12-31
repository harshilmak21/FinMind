from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.core.database import SessionLocal
from app.models import EmailRecord , Transaction
from app.ingestion.categorizer import categorize_transaction


def save_transaction(
        gmail_message_id , 
        sender , 
        subject , 
        body_text ,
        transaction_data
):
    db = SessionLocal()

    try:
        # 1.Find or Creat the Enail Record

        email_record  = db.scalar(
            select(EmailRecord).where(
                EmailRecord.gmail_message_id == gmail_message_id
            )
        )

        if not email_record:
            email_record = EmailRecord(
                gmail_message_id = gmail_message_id,
                sender = sender,
                subject = subject , 
                body_text = body_text,
                processing_status = "pending"
            )

            db.add(email_record)
            db.flush()


        #checking existing transaction
        existing_transaction = db.scalar(
            select(Transaction).where(
                Transaction.transaction_id == transaction_data["transaction_id"]
            )
        )

        if existing_transaction:
            email_record.processing_status = "processed"
            db.commit()

            print("duplicate skipped!!")
            return False

        #creating category and transaction
        category = categorize_transaction(
            transaction_data["payee"]
        )

        print(f"Payee: {transaction_data['payee']}")
        print(f"Assigned category: {category}")


        transaction = Transaction(
            email_record=email_record,
            payee=transaction_data["payee"],
            amount=transaction_data["amount"],
            currency=transaction_data["currency"],
            channel=transaction_data["channel"],
            transaction_id=transaction_data["transaction_id"],
            status=transaction_data["status"],
            category=category,
            transaction_datetime=transaction_data["transaction_datetime"]
        )

        db.add(transaction)
        


        email_record.processing_status = "processed" # updating the status

        db.commit()

        print("Transaction saved successfully!")
        return True

    except IntegrityError:
        db.rollback()
        print("Duplicate record detected. Skipping.")
        return False

    except Exception as error:
        db.rollback()
        print("Database error:", error)
        raise

    finally:
        db.close()

def get_processed_message_ids(gmail_message_ids):

    if not gmail_message_ids:
        return set()

    db = SessionLocal()

    try:
        result = db.scalars(
            select(EmailRecord.gmail_message_id).where(
                EmailRecord.gmail_message_id.in_(
                    gmail_message_ids
                ),
                EmailRecord.processing_status == "processed"
            )
        )

        return set(result.all())

    finally:
        db.close()


def update_email_status(
    gmail_message_id,
    sender,
    subject,
    body_text,
    status
):
    db = SessionLocal()

    try:
        email_record = db.scalar(
            select(EmailRecord).where(
                EmailRecord.gmail_message_id == gmail_message_id
            )
        )

        if not email_record:
            email_record = EmailRecord(
                gmail_message_id=gmail_message_id,
                sender=sender,
                subject=subject,
                body_text=body_text,
                processing_status=status
            )
            db.add(email_record)
        else:
            email_record.processing_status = status

        db.commit()

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()




        