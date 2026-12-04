
def calculate_score(difficulty, correct):

    if not isinstance(difficulty, str):
        raise TypeError("Difficulty must be a string.")

    if not isinstance(correct, bool):
        raise TypeError("Correct must be a Boolean.")

    difficulty = difficulty.title()

    scoring_values = {
        "Easy": 10,
        "Medium": 20,
        "Hard": 30
    }

    if difficulty not in scoring_values:
        raise ValueError(
            "Invalid difficulty. Choose Easy, Medium, or Hard."
        )

    if not correct:
        return 0

    return scoring_values[difficulty]
