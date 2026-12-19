import unittest
from app.ingestion.categorizer import categorize_transaction

class TestCategorizer(unittest.TestCase):

    def test_transport(self):

        self.assertEqual(
            categorize_transaction("ABC Petrol Pump"), 
            "Transport"
        )

    def test_food(self) : 
        self.assertEqual(
            categorize_transaction("City Restaurant"),
            "Food & Dinning"
        )

    def test_healthcare(self):

        self.assertEqual(
            categorize_transaction("ABC Medical Store")  ,
            "Healthcare"
        )

    def test_empty_payee(self):
        self.assertEqual(
            categorize_transaction(""),
            "Uncategorized"
         )

    def test_unknown_payee(self):
     self.assertEqual(
        categorize_transaction("ASHOK PA"),
        "Uncategorized"
    )

if __name__ == "__main__":
    unittest.main()