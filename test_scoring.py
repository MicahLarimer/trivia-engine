
import unittest

from scoring import calculate_score


class TestScoring(unittest.TestCase):

    def test_easy_correct_answer(self):
        self.assertEqual(calculate_score("Easy", True), 10)

    def test_medium_correct_answer(self):
        self.assertEqual(calculate_score("Medium", True), 20)

    def test_hard_correct_answer(self):
        self.assertEqual(calculate_score("Hard", True), 30)

    def test_incorrect_answer(self):
        self.assertEqual(calculate_score("Easy", False), 0)

    def test_invalid_difficulty(self):
        with self.assertRaises(ValueError):
            calculate_score("Expert", True)


if __name__ == "__main__":
    unittest.main()
