import unittest

from eco_customer_feedback_analytics import categorize, summarize


class FeedbackTests(unittest.TestCase):
    def test_categorizes_explicit_keyword_hits(self) -> None:
        self.assertEqual(categorize("Great and helpful"), "positive")
        self.assertEqual(categorize("Slow and broken"), "negative")
        self.assertEqual(categorize("good but slow"), "mixed_or_neutral")
        self.assertEqual(categorize("No keywords"), "mixed_or_neutral")

    def test_returns_all_category_counts(self) -> None:
        self.assertEqual(
            summarize(["easy", "broken"]),
            {"positive": 1, "negative": 1, "mixed_or_neutral": 0},
        )


if __name__ == "__main__":
    unittest.main()
