
from app.ingestion.gmail_client import get_gmail_service
from app.ingestion.inspect_message_body import extract_text
from app.ingestion.transaction_parser import parse_transaction_email
from app.ingestion.database_saver import (
    save_transaction,
    update_email_status,
    get_processed_message_ids
)
from app.ingestion.gmail_retry import execute_with_retry
from app.ingestion.categorizer import categorize_transaction

def is_transaction_email(subject):
    if not subject:
        return False

    return "DEBIT TRANSACTION ALERT" in subject.upper()


def get_header(headers, header_name):
    """
    Extract a particular header from Gmail metadata.
    """
    for header in headers:
        if header["name"].lower() == header_name.lower():
            return header["value"]

    return None


def process_transactions():

    service = get_gmail_service()

    query = 'newer_than:90d from:noreplyubi-txn@ubi.bank.in'

    messages = []
    next_page_token = None

    #email fetchingg with paginations
    while True:
        response = execute_with_retry(
            service.users().messages().list(
                userId="me",
                q=query,
                maxResults=100,
                pageToken=next_page_token
            )
        )

        messages.extend(response.get("messages", []))
        next_page_token = response.get("nextPageToken")

        if not next_page_token:
            break

    print("Emails found:", len(messages))

    
    gmail_message_ids = [item["id"] for item in messages] # checking already processed emails

    processed_ids = get_processed_message_ids(
        gmail_message_ids
    )

    messages_to_process = [
        item for item in messages
        if item["id"] not in processed_ids
    ]

    print("Already processed:", len(processed_ids))
    print("Remaining to process:", len(messages_to_process))

   
    total_saved = 0
    total_duplicates = 0
    total_failed = 0
    total_ignored = 0

    # Process only new emails
    for item in messages_to_process:

        message_id = item["id"]

        try:
            message = execute_with_retry(
                service.users().messages().get(
                    userId="me",
                    id=message_id,
                    format="full"
                )
            )

            payload = message.get("payload", {})

            # Extract email headers
            headers = payload.get("headers", [])

            sender = get_header(headers, "From")
            subject = get_header(headers, "Subject")

            # Ignore emails that are not transaction alerts
            if not is_transaction_email(subject):

                update_email_status(
                    gmail_message_id=message_id,
                    sender=sender,
                    subject=subject,
                    body_text="",
                    status="ignored"
                )

                total_ignored += 1

                print("Non-transaction email ignored:", subject)
                continue

            # Extract email body
            email_parts = extract_text(
                service,
                message_id,
                payload
            )

            email_text = "\n".join(email_parts)

            
            transaction = parse_transaction_email(email_text)# parsing transaction details
            category = categorize_transaction(transaction["payee"])
            transaction["category"] = category

            print(
                f"Payee : {transaction['payee']} |"
                f"Category : {category}"
            )


            # Save transaction in PostgreSQL
            saved = save_transaction(
                gmail_message_id=message_id,
                sender=sender,
                subject=subject,
                body_text=email_text,
                transaction_data=transaction
            )

            if saved:
                total_saved += 1
            else:
                total_duplicates += 1

        except ValueError as error:

            total_failed += 1

            update_email_status(
                gmail_message_id=message_id,
                sender=sender,
                subject=subject,
                body_text=email_text if "email_text" in locals() else "",
                status="failed"
            )

            print("Could not parse email:", message_id)
            print("Reason:", error)

    # Import summary
    print("\n========== IMPORT SUMMARY ==========")

    print("Total emails fetched:", len(messages))
    print("Already processed:", len(processed_ids))
    print("New emails processed:", len(messages_to_process))
    print("Transactions saved:", total_saved)
    print("Duplicates skipped:", total_duplicates)
    print("Ignored emails:", total_ignored)
    print("Failed to parse:", total_failed)


if __name__ == "__main__":
    process_transactions()
