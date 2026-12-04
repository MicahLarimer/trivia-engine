
import unittest

from questions import (
    get_questions_by_category,
    get_questions_by_difficulty,
    get_questions_by_category_and_difficulty,
    get_selected_questions,
    question_bank
)


class TestQuestionFiltering(unittest.TestCase):

    def test_history_category(self):
        questions = get_questions_by_category("History")

        self.assertEqual(len(questions), 2)

        for question in questions:
            self.assertEqual(question.category, "History")

    def test_hard_difficulty(self):
        questions = get_questions_by_difficulty("Hard")

        self.assertEqual(len(questions), 2)

        for question in questions:
            self.assertEqual(question.difficulty, "Hard")

    def test_category_and_difficulty(self):
        questions = get_questions_by_category_and_difficulty(
            "Space & Astronomy", "Hard"
        )

        self.assertEqual(len(questions), 1)
        self.assertEqual(questions[0].question_id, "SPACE002")

    def test_space_mixed_difficulty(self):
        questions = get_selected_questions(
            "Space & Astronomy", "Mixed"
        )

        question_ids = {question.question_id for question in questions}

        self.assertEqual(question_ids, {"SPACE001", "SPACE002"})

    def test_all_categories_mixed(self):
        questions = get_selected_questions("All", "Mixed")

        self.assertEqual(len(questions), len(question_bank))

        question_ids = {question.question_id for question in questions}

        self.assertEqual(question_ids, set(question_bank.keys()))


if __name__ == "__main__":
    unittest.main()
