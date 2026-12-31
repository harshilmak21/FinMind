from sqlalchemy import select

from app.core.database import SessionLocal
from app.models import Transaction

VALID_CATEGORIES = [
    "Food & Dining",
    "Groceries",
    "Transport",
    "Healthcare",
    "Entertainment",
    "Smoking",
    "Shopping",
    "Bills & Utilities",
    "Education",
    "Other",
]


def get_uncategorized_transaction():

    """
    Retrive transactions that need manual categoization."""

    db = SessionLocal()

    try:

        transactions = db.scalars(
            select(Transaction).where(
                Transaction.category == "Uncategorized"
            ).order_by(Transaction.transaction_datetime.desc())
        ).all()

        return [
            {
                "id": transaction.id,
                "payee": transaction.payee,
                "merchant_name": transaction.merchant_name,
                "amount": float(transaction.amount),
                "date": transaction.transaction_datetime,
                "category": transaction.category,
            }
            for transaction in transactions
        ]

    finally :
        db.close()


def update_transaction(transaction_id , merchant_name , category):

    """Update verified merchant name and category.."""

    if category not in VALID_CATEGORIES:
        raise ValueError("Invalid transaction category.")
    if not merchant_name or not merchant_name.strip():

        raise ValueError("merchant name can not be empty")

    db = SessionLocal()


    try:
        transaction = db.scalar(
            select(Transaction).where(
                Transaction.id == transaction_id
            )
        )

        if not transaction:
            raise ValueError("transaction not found.")

        transaction.merchant_name = merchant_name.strip()
        transaction.category = category

        db.commit()

        return True

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()