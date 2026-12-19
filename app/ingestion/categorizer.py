import re

CATEGORY_RULES = {
    "Food & Dinning" : [
        "restaurant" , 
        "cafe" , 
        "hotel",
        "food" , 
        "Pizza"
    ],

    "Groceries" : [
        "grocery" , 
        "supermarket" , 
        "mart" , 
        "provision story" , 
        "Pan Parlour",
        "PA"
    ],

    "Transport" : [
        "petrol" ,
        "uber" , 
        "Rapido"
    ],


    "Healthcare": [
        "medical",
        "pharmacy",
        "hospital",
        "clinic"
    ],


    "Entertainment": [
        "cinema",
        "movie",
    ]

}

def categorize_transaction(payee):
    """
    Categorize a transaction using keyword-based rules.

    Returns Uncategorized when no rule matches.
    """

    if not payee:
        return "Uncategorized"

    normalized_payee = re.sub(
        r"\s+",
        " ",
        payee.lower().strip()

    )

    for category , keywords in CATEGORY_RULES.items():

        for keyword in keywords:

            if keyword in normalized_payee:
                return category

    return "Uncategorized"