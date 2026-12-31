from app.transactions.transaction_service import (
    get_uncategorized_transaction,
    update_transaction,
)

transactions = get_uncategorized_transaction()

print(f"Uncategorized transactions : {len(transactions)}")

if transactions:

    transaction = transactions[0]

    print("\n Testing transaction: ")
    print(transaction)

    result = update_transaction(
        transaction_id = transaction["id"],
        merchant_name = "Test Merchant",
        category = "Shopping"
    )


    print("\n Update successful : " , result)
