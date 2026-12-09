
import unittest
import pandas as pd
import numpy as np


class TestExpenseAnalysis(unittest.TestCase):

    # Test 1: Normal data
    def test_normal_data(self):
        df = pd.DataFrame({
            "transaction_id": ["T001", "T002"],
            "category": ["Printing", "Travel"],
            "amount": [100, 200]
        })

        self.assertEqual(len(df), 2)
        self.assertEqual(df["amount"].sum(), 300)

    # Test 2: Empty table
    def test_empty_data(self):
        df = pd.DataFrame(
            columns=["transaction_id", "category", "amount"]
        )

        self.assertTrue(df.empty)

    # Test 3: All amounts missing
    def test_all_missing_amounts(self):
        df = pd.DataFrame({
            "transaction_id": ["T001", "T002"],
            "category": ["Printing", "Travel"],
            "amount": [np.nan, np.nan]
        })

        self.assertTrue(df["amount"].isna().all())

    # Test 4: Unexpected category
    def test_unexpected_category(self):
        df = pd.DataFrame({
            "transaction_id": ["T001"],
            "category": ["Miscellaneous"],
            "amount": [500]
        })

        self.assertIn("Miscellaneous", df["category"].values)

    # Test 5: Duplicate transaction ID
    def test_duplicate_id(self):
        df = pd.DataFrame({
            "transaction_id": ["T001", "T001"],
            "category": ["Printing", "Printing"],
            "amount": [100, 100]
        })

        cleaned = df.drop_duplicates(
            subset=["transaction_id"]
        )

        self.assertEqual(len(cleaned), 1)


if __name__ == "__main__":
    unittest.main()
