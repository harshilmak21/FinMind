
import streamlit as st
import plotly.express as px

from datetime import date
from sqlalchemy import select, func

from app.core.database import SessionLocal
from app.models import Transaction


# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="FinMind Dashboard",
    page_icon="💰",
    layout="wide"
)


# -------------------------------
# DATABASE FUNCTIONS
# -------------------------------

def get_dashboard_data(month, year):

    db = SessionLocal()

    try:

        # Filter successful transactions for selected month
        month_filter = [
            func.extract(
                "month", Transaction.transaction_datetime
            ) == month,

            func.extract(
                "year", Transaction.transaction_datetime
            ) == year,

            Transaction.status.ilike("success")
        ]

        # Total spending
        total_spending = db.scalar(
            select(
                func.coalesce(
                    func.sum(Transaction.amount), 0
                )
            ).where(*month_filter)
        )

        # Transaction count
        transaction_count = db.scalar(
            select(func.count(Transaction.id))
            .where(*month_filter)
        )

        # Spending by category
        category_data = db.execute(
            select(
                Transaction.category,
                func.sum(Transaction.amount).label("total")
            )
            .where(*month_filter)
            .group_by(Transaction.category)
            .order_by(func.sum(Transaction.amount).desc())
        ).all()

        # Recent transactions
        recent_transactions = db.execute(
            select(
                Transaction.transaction_datetime,
                Transaction.payee,
                Transaction.amount,
                Transaction.category,
                Transaction.status
            )
            .where(*month_filter)
            .order_by(
                Transaction.transaction_datetime.desc()
            )
            .limit(10)
        ).all()

        return {
            "total_spending": float(total_spending),
            "transaction_count": transaction_count,
            "categories": [
                {
                    "category": row.category,
                    "amount": float(row.total)
                }
                for row in category_data
            ],
            "recent_transactions": [
                {
                    "Date": row.transaction_datetime,
                    "Payee": row.payee,
                    "Amount (₹)": float(row.amount),
                    "Category": row.category,
                    "Status": row.status
                }
                for row in recent_transactions
            ]
        }

    finally:
        db.close()


# -------------------------------
# DASHBOARD UI
# -------------------------------

st.title("💰 FinMind")
st.subheader("Your Personal Finance Dashboard")

st.write(
    "Monitor your spending and understand "
    "where your money goes."
)

# Month and year selection
today = date.today()

col1, col2 = st.columns(2)

with col1:
    month = st.selectbox(
        "Select month",
        range(1, 13),
        index=today.month - 1,
        format_func=lambda m: date(2000, m, 1).strftime("%B")
    )

with col2:
    year = st.selectbox(
        "Select year",
        range(today.year - 3, today.year + 1),
        index=3
    )


# Fetch database data
try:
    data = get_dashboard_data(month, year)

except Exception as error:
    st.error(f"Could not load dashboard data: {error}")
    st.stop()


# -------------------------------
# FINANCIAL METRICS
# -------------------------------

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Spending",
        f"₹{data['total_spending']:,.2f}"
    )

with col2:
    st.metric(
        "Successful Transactions",
        data["transaction_count"]
    )


# -------------------------------
# CATEGORY CHART
# -------------------------------

st.divider()

st.subheader("Spending by Category")

if data["categories"]:

    category_df = data["categories"]

    fig = px.pie(
        category_df,
        names="category",
        values="amount",
        hole=0.45
    )

    fig.update_layout(
        margin=dict(t=20, b=20, l=20, r=20)
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No spending data available for this month.")


# -------------------------------
# RECENT TRANSACTIONS
# -------------------------------

st.divider()

st.subheader("Recent Transactions")

if data["recent_transactions"]:

    st.dataframe(
        data["recent_transactions"],
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No transactions found for this month.")


st.caption("FinMind | Personal Finance Assistant")
