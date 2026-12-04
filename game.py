
from questions import get_selected_questions
from scoring import calculate_score
from datetime import datetime
from storage import save_game_history, save_players


def run_game(players, selected_category, selected_difficulty):

    if not players:
        raise ValueError("At least one player is required.")

    selected_questions = get_selected_questions(
        selected_category, selected_difficulty
    )

    if not selected_questions:
        raise ValueError(
            "No questions found for the selected category and difficulty."
        )

    # Track scores for this game
    game_scores = {player.player_id: 0 for player in players}

    question_number = 0

    # Process each selected question
    for question in selected_questions:
        starting_player = question_number % len(players)

        # Display question once
        print(question.prompt)
        print(question.choices)

        # Give each player an opportunity
        for _ in range(len(players)):
            player_index = (starting_player + _) % len(players)
            current_player = players[player_index]

            print(f"{current_player.name}'s turn!")
            answer = input("Your answer (A-D): ").strip().upper()

            while answer not in question.choices:
                print("Invalid answer. Please enter A, B, C, or D.")
                answer = input("Your answer (A-D): ").strip().upper()

            correct = question.answer_checking(answer)
            points_earned = calculate_score(question.difficulty, correct)

            if correct:
                game_scores[current_player.player_id] += points_earned
                print(
                    f"Correct! {current_player.name} "
                    f"earned {points_earned} points!"
                )
                break
            else:
                print("Incorrect!")

        question_number += 1

    # Determine winner(s)
    highest_score = max(game_scores.values())

    winners = [
        player for player in players
        if game_scores[player.player_id] == highest_score
    ]

    # Update player statistics
    for player in players:
        score = game_scores[player.player_id]
        won = len(winners) == 1 and player == winners[0]

        player.record_game(score, won)

    save_players(players)

    # Prepare game history
    game_players = [
        {
            "player_id": player.player_id,
            "name": player.name,
            "score": game_scores[player.player_id]
        }
        for player in players
    ]

    game_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    game_record = {
        "game_date": game_date,
        "players": game_players,
        "winner": winners[0].player_id if len(winners) == 1 else None
    }

    save_game_history(game_record)

    # Display final results
    print("\n=== FINAL SCORES ===")

    for player in players:
        print(f"{player.name}: {game_scores[player.player_id]} points")

    if len(winners) == 1:
        print(f"\nWinner: {winners[0].name}!")
    else:
        print("\nThe game ended in a tie!")
