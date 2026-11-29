from questions import get_selected_questions
from scoring import calculate_score


def run_game(player,selected_category, selected_difficulty):
    selected_questions = get_selected_questions(selected_category, selected_difficulty)
    if not selected_questions:
       raise ValueError("No questions found for the selected category and difficulty.")
    game_score = 0
    for question in selected_questions:
        print(question.prompt)
        print(question.choices)
        answer = input("Your answer (A-D): ").strip().upper()
        correct = question.answer_checking(answer)
        points_earned = calculate_score(question.difficulty, correct)
        game_score += points_earned
        if correct:
            print(f"You got the correct answer and earned {points_earned} points!")
        else:
            print("Your answer was incorrect: " + question.correct_answer)
    player.record_game(game_score, False)     
    print(f"Final score: {game_score}")
    
