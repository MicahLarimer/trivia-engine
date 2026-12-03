from player import Player
from storage import load_players

def display_main_menu():
    print("=== TRIVIA ENGINE ===")
    print("1. Start Game")
    print("2. View Leaderboard")
    print("3. Exit")
    
def get_menu_choice():
    while True:
        choice = input("Enter your selection: ")
        if choice in ("1", "2", "3"):
            return choice
        else:
            print("Invalid choice. Enter a number between (1-3)")
            
def handle_menu_choice(choice):
    if choice == "1":
        print("Starting a new game...")
    elif choice == "2":
        print("Leaderboard coming soon!")
    elif choice == "3":
        print("Goodbye!")
        
def get_category_choice():
    print("1. History")
    print("2. Literature")
    print("3. Philosophy")
    print("4. Science")
    print("5. Geography")
    print("6. Space & Astronomy")
    print("7. All Categories")
    
    categories = {
    "1": "History",
    "2": "Literature",
    "3": "Philosophy",
    "4": "Science",
    "5": "Geography",
    "6": "Space & Astronomy",
    "7": "All"
}
    while True:
        choice = input("Enter your selection: ")
        if choice in categories:
            return categories[choice]
        else:
            print("Invalid choice. Enter a number between (1-7)")
            
def get_difficulty_choice():
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    print("4. Mixed")
    
    difficulties = {
        "1" : "Easy",
        "2" : "Medium",
        "3" : "Hard", 
        "4" : "Mixed"
    }
    
    while True:
        choice = input("Enter your selection: ")
        if choice in difficulties:
            return difficulties[choice]
        else:
            print("Invalid choice. Enter a number between (1-4)")
            
def get_player_name():
    while True:
        name = input("Enter your name: ").strip()
        if name:
            break
        else:
            print("Enter a valid name.")
    return name
        
def get_player_count():
    print("2 Players")
    print("3 Players")
    print("4 Players")
    player_count = {
        "2" : 2,
        "3" : 3,
        "4" : 4
    }
    while True:
        choice = input("Enter your selection: ")
        if choice in player_count:
            return player_count[choice]
        else:
            print("Invalid choice. Enter a number between (2-4)")

def get_players(player_count):
    saved_players = load_players()
    next_player_number = max(
    (int(saved_player.player_id[1:]) for saved_player in saved_players),
    default=0
) + 1
    players = []
    for player in range(player_count):
        player_name = get_player_name()
        existing_player_found = False
        
        for saved_player in saved_players:
            if saved_player.name.lower() == player_name.lower():
                players.append(saved_player)
                existing_player_found = True
                
        if not existing_player_found:
            player_id = "P" + str(next_player_number).zfill(3)
            new_player = Player(player_id, player_name)
            players.append(new_player)
            next_player_number += 1
            
    return players
    
def run_menu():
    display_main_menu()
    choice = get_menu_choice()
    handle_menu_choice(choice)
        