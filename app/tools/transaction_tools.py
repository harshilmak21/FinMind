
from sqlalchemy import func, select

from app.core.database import SessionLocal
from app.models import Transaction


def get_monthly_spending(month, year):

    db = SessionLocal()

    try:
        total = db.scalar(
            select(
                func.coalesce(func.sum(Transaction.amount), 0)
            ).where(
                func.extract(
                    "month", Transaction.transaction_datetime
                ) == month,
                func.extract(
                    "year", Transaction.transaction_datetime
                ) == year,
                Transaction.status.ilike("success")
            )
        )

        print(" Month:", month)
        print(" Year:", year)
        print(" Total:", total)

        return {
            "month": month,
            "year": year,
            "total_spending": float(total)
        }

    finally:
        db.close()



if __name__ == "__main__":

    result = get_monthly_spending(12, 2026)

    print(result)
