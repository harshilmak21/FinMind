import re

# Confirmed merchant-specific classifications
MERCHANT_OVERRIDES = {
    "rambaug": "Smoking",
    "anjani p": "Transport",
}

CATEGORY_RULES = {
    "Food & Dining": [
        "restaurant", "cafe", "hotel",
        "food", "pizza", "bakery",
    ],
    "Groceries": [
        "grocery", "supermarket", "mart",
        "provision store",
    ],
    "Transport": [
        "petrol", "petrol pump", "petrol station",
        "fuel", "diesel", "uber", "rapido",
    ],
    "Healthcare": [
        "medical", "pharmacy", "hospital", "clinic",
    ],
    "Entertainment": [
        "cinema", "movie",
    ],
    "Smoking": [
        "cigarette", "cigarettes", "tobacco",
    ],
}


def categorize_transaction(payee):
    if not payee:
        return "Uncategorized"

    normalized = re.sub(
        r"\s+", " ", payee.lower().strip()
    ).strip(" .,;:-")

    # 1. Confirmed merchant overrides
    if normalized in MERCHANT_OVERRIDES:
        return MERCHANT_OVERRIDES[normalized]

    # 2. Pan Parlour naming patterns
    if re.search(r"\bpa$", normalized):
        return "Smoking"

    if re.search(r"\bpan\s+parl(?:our|or)$", normalized):
        return "Smoking"

    # Abbreviated Pan Parlour, e.g. Om pan p
    if re.search(r"\bpan\s+p$", normalized):
        return "Smoking"

    # 3. Other category keywords
    for category, keywords in CATEGORY_RULES.items():
        for keyword in keywords:
            if keyword in normalized:
                return category

    return "Uncategorized"

# if __name__ == "__main__":

#     test_payees = [
#     "RAMBAUG",
#     "ANJANI P",
#     "Om pan p",
#     "ASHOK PA",
#     "ROYAL PAN PARLOUR",
#     "ASHOK PETROL PUMP",
# ]

# for payee in test_payees:
#     print(payee, "->", categorize_transaction(payee))