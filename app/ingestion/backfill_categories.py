from sqlalchemy import select

from app.core.database import SessionLocal
from app.models import Transaction
from app.ingestion.categorizer import categorize_transaction


def backfill_categories():

    db = SessionLocal()

    try:

        transactions = db.scalars(
            select(Transaction).where(
                Transaction.category == "Uncategorized"
            )
        ).all()

        updated = 0

        for transaction in transactions:
            category = categorize_transaction(transaction.payee)

            if category != "Uncategorized":
                transaction.category = category
                updated += 1

        db.commit()

        print(f"Successfully updated: {updated}")
        print(
            f"Still Uncategorized: "
            f"{len(transactions) - updated}"
        )

    except Exception as error:
        db.rollback()
        print("Backfill failed : ",error )
        raise

    finally:
        db.close()


if __name__ == "__main__":
    backfill_categories()