from sqlalchemy import select
from collections import Counter

from app.core.database import SessionLocal
from app.models import Transaction
from app.ingestion.categorizer import categorize_transaction

def preview_categorization():
    db = SessionLocal()

    try :
        transactions = db.scalars(
            select(Transaction).where(
                Transaction.category == "Uncategorized"
            )
        ).all()

        counts = Counter()

        print("\n CATEGORIZATION PREVIEW \n")

        for transaction in transactions:

            proposed_category = categorize_transaction(
                transaction.payee
            )

            counts[proposed_category] += 1

            if proposed_category != "Uncategorized" :
                print(
                    f"{transaction.payee:<30}"
                    f"-> {proposed_category}"
                )

        print("\n SUMMARY")

        for category , count in counts.items():

            print(f" {category} : {count}")

        print(f"\n Total Uncategorized records checked : {len(transactions)}")

    finally:db.close()


if __name__ == "__main__":

    preview_categorization()