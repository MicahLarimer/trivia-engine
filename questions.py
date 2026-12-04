
import random


class Question:

    def __init__(
        self,
        question_id,
        category,
        difficulty,
        prompt,
        choices,
        correct_answer
    ):
        self.question_id = question_id
        self.category = category
        self.difficulty = difficulty
        self.prompt = prompt
        self.choices = choices
        self.correct_answer = correct_answer

    def answer_checking(self, answer):
        return answer.strip().upper() == self.correct_answer


question_bank = {
    "HIST001": Question(
        "HIST001", "History", "Easy",
        "Who was the first Roman emperor?",
        {
            "A": "Julius Caesar",
            "B": "Augustus",
            "C": "Nero",
            "D": "Marcus Aurelius"
        },
        "B"
    ),

    "LIT001": Question(
        "LIT001", "Literature", "Medium",
        "Who wrote the Divine Comedy?",
        {
            "A": "Geoffrey Chaucer",
            "B": "John Milton",
            "C": "Dante Alighieri",
            "D": "William Shakespeare"
        },
        "C"
    ),

    "SPACE001": Question(
        "SPACE001", "Space & Astronomy", "Medium",
        "Which planet is known as the Red Planet?",
        {
            "A": "Venus",
            "B": "Jupiter",
            "C": "Mercury",
            "D": "Mars"
        },
        "D"
    ),

    "HIST002": Question(
        "HIST002", "History", "Easy",
        "In what year did the Battle of Hastings take place?",
        {
            "A": "1066",
            "B": "1215",
            "C": "1415",
            "D": "1485"
        },
        "A"
    ),

    "LIT002": Question(
        "LIT002", "Literature", "Easy",
        "Who wrote the novel Frankenstein?",
        {
            "A": "Jane Austen",
            "B": "Mary Shelley",
            "C": "Charlotte Brontë",
            "D": "George Eliot"
        },
        "B"
    ),

    "PHIL001": Question(
        "PHIL001", "Philosophy", "Medium",
        "Which ancient Greek philosopher wrote The Republic?",
        {
            "A": "Aristotle",
            "B": "Socrates",
            "C": "Plato",
            "D": "Epicurus"
        },
        "C"
    ),

    "PHIL002": Question(
        "PHIL002", "Philosophy", "Hard",
        "Which philosopher developed the concept of the categorical imperative?",
        {
            "A": "Friedrich Nietzsche",
            "B": "David Hume",
            "C": "John Locke",
            "D": "Immanuel Kant"
        },
        "D"
    ),

    "SCI001": Question(
        "SCI001", "Science", "Easy",
        "What process allows plants to convert sunlight into chemical energy?",
        {
            "A": "Photosynthesis",
            "B": "Respiration",
            "C": "Fermentation",
            "D": "Transpiration"
        },
        "A"
    ),

    "SCI002": Question(
        "SCI002", "Science", "Medium",
        "What is the SI unit used to measure force?",
        {
            "A": "Joule",
            "B": "Newton",
            "C": "Watt",
            "D": "Pascal"
        },
        "B"
    ),

    "GEO001": Question(
        "GEO001", "Geography", "Easy",
        "Which country has the largest land area in the world?",
        {
            "A": "Canada",
            "B": "China",
            "C": "Russia",
            "D": "United States"
        },
        "C"
    ),

    "GEO002": Question(
        "GEO002", "Geography", "Medium",
        "Which body of water separates Alaska from eastern Russia?",
        {
            "A": "Strait of Gibraltar",
            "B": "Strait of Malacca",
            "C": "Bosporus Strait",
            "D": "Bering Strait"
        },
        "D"
    ),

    "SPACE002": Question(
        "SPACE002", "Space & Astronomy", "Hard",
        "What is the name of the boundary surrounding a black hole beyond which nothing, including light, can escape?",
        {
            "A": "Event horizon",
            "B": "Accretion disk",
            "C": "Singularity",
            "D": "Photon sphere"
        },
        "A"
    ),

    "SPACE003": Question(
        "SPACE003", "Space & Astronomy", "Easy",
        "Which planet is the largest in our solar system?",
        {
            "A": "Saturn",
            "B": "Jupiter",
            "C": "Neptune",
            "D": "Earth"
        },
        "B"
    ),

    "SPACE004": Question(
        "SPACE004", "Space & Astronomy", "Easy",
        "What is the name of the galaxy that contains our solar system?",
        {
            "A": "Andromeda",
            "B": "Whirlpool Galaxy",
            "C": "Milky Way",
            "D": "Sombrero Galaxy"
        },
        "C"
    ),

    "SPACE005": Question(
        "SPACE005", "Space & Astronomy", "Medium",
        "What are the two natural moons of Mars called?",
        {
            "A": "Europa and Ganymede",
            "B": "Titan and Enceladus",
            "C": "Phobos and Deimos",
            "D": "Triton and Charon"
        },
        "C"
    ),

    "SPACE006": Question(
        "SPACE006", "Space & Astronomy", "Medium",
        "What type of galaxy is the Milky Way?",
        {
            "A": "Elliptical",
            "B": "Barred spiral",
            "C": "Irregular",
            "D": "Lenticular"
        },
        "B"
    ),

    "SPACE007": Question(
        "SPACE007", "Space & Astronomy", "Hard",
        "Which planet has an axial tilt of approximately 98 degrees?",
        {
            "A": "Neptune",
            "B": "Saturn",
            "C": "Uranus",
            "D": "Venus"
        },
        "C"
    ),

    "SPACE008": Question(
        "SPACE008", "Space & Astronomy", "Hard",
        "Which planet has a rotation period longer than its orbital period around the Sun?",
        {
            "A": "Mercury",
            "B": "Venus",
            "C": "Mars",
            "D": "Jupiter"
        },
        "B"
    )
}


def get_questions_by_category(selected_category):
    return [
        question
        for question in question_bank.values()
        if question.category == selected_category
    ]


def get_questions_by_difficulty(selected_difficulty):
    return [
        question
        for question in question_bank.values()
        if question.difficulty == selected_difficulty
    ]


def get_questions_by_category_and_difficulty(
    selected_category,
    selected_difficulty
):
    return [
        question
        for question in question_bank.values()
        if question.category == selected_category
        and question.difficulty == selected_difficulty
    ]


def get_selected_questions(selected_category, selected_difficulty):
    selected_questions = [
        question
        for question in question_bank.values()
        if (
            selected_category == "All"
            or question.category == selected_category
        )
        and (
            selected_difficulty == "Mixed"
            or question.difficulty == selected_difficulty
        )
    ]

    random.shuffle(selected_questions)

    return selected_questions
