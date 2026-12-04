
import json
from pathlib import Path
from player import Player

DATA_DIR = Path(__file__).resolve().parent / "data"
PLAYERS_FILE = DATA_DIR / "players.json"
GAME_HISTORY_FILE = DATA_DIR / "game_history.json"


def save_players(players, file_path=PLAYERS_FILE):
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    saved_players = load_players(file_path)

    for player in players:
        existing_player_found = False

        for index, saved_player in enumerate(saved_players):
            if saved_player.player_id == player.player_id:
                saved_players[index] = player
                existing_player_found = True
                break

        if not existing_player_found:
            saved_players.append(player)

    player_data = []

    for player in saved_players:
        player_dict = {
            "player_id": player.player_id,
            "name": player.name,
            "games_played": player.games_played,
            "total_points": player.total_points,
            "wins": player.wins,
            "average_score": player.average_score
        }
        player_data.append(player_dict)

    with open(file_path, "w") as file:
        json.dump(player_data, file, indent=4)


def load_players(file_path=PLAYERS_FILE):
    try:
        with open(file_path, "r") as file:
            player_data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

    players = []

    for player in player_data:
        new_player = Player(
            player["player_id"],
            player["name"],
            player["games_played"],
            player["total_points"],
            player["wins"],
            player["average_score"]
        )

        players.append(new_player)

    return players


def save_game_history(game_record, file_path=GAME_HISTORY_FILE):
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    game_history = []

    try:
        with open(file_path, "r") as file:
            game_history = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        game_history = []

    game_history.append(game_record)

    with open(file_path, "w") as file:
        json.dump(game_history, file, indent=4)


def load_game_history(file_path=GAME_HISTORY_FILE):
    try:
        with open(file_path, "r") as file:
            game_history = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

    return game_history
