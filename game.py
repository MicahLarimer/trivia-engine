
from questions import get_selected_questions
from scoring import calculate_score


def run_game(players, selected_category, selected_difficulty):
    selected_questions = get_selected_questions(
        selected_category, selected_difficulty
    )

    if not selected_questions:
        raise ValueError("No questions found for the selected category and difficulty.")

    question_number = 0

    for question in selected_questions:
        starting_player = question_number % len(players)

        for turn in range(len(players)):
            player_index = (starting_player + turn) % len(players)
            current_player = players[player_index]

            print(question.prompt)
            print(question.choices)

            print(f"{current_player.name}'s turn!")
            answer = input("Your answer (A-D): ").strip().upper()

            correct = question.answer_checking(answer)
            points_earned = calculate_score(question.difficulty, correct)

            if correct:
                current_player.total_points += points_earned
                print(f"Correct! {current_player.name} earned {points_earned} points!")
                break
            else:
                print("Incorrect!")

        question_number += 1

    print("\n=== FINAL SCORES ===")
    for player in players:
        print(f"{player.name}: {player.total_points} points")
