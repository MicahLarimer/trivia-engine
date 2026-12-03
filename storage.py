import json
from player import Player
from datetime import datetime

def save_players(players):
    player_data = []
    for player in players:
        player_dict = {
            "player_id" : player.player_id,
            "name" : player.name,
            "games_played" : player.games_played,
            "total_points" : player.total_points,
            "wins" : player.wins,
            "average_score" : player.average_score
        }
        player_data.append(player_dict)
    with open("data/players.json", "w") as file:
        json.dump(player_data, file, indent=4)
            
            

def load_players():
    try:
        with open("data/players.json", "r") as file:
            player_data = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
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

def save_game_history(game_record):
    game_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    game_history = []
    try:
        with open("data/game_history.json", "r") as file:
            game_history = json.load(file)
        
    except FileNotFoundError:
        
        game_history = []
    except json.JSONDecodeError:
        game_history = []
    
    game_history.append(game_record)

    with open("data/game_history.json", "w") as file:
        json.dump(game_history, file, indent=4)
        
        
def load_game_history():
    try:
        with open("data/game_history.json", "r") as file:
            game_history = json.load(file)
    except FileNotFoundError:
         game_history = []
    except json.JSONDecodeError:
         game_history = []
        
    return game_history


