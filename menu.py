from player import Player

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
    players = []
    for player in range(player_count):
        player_name = get_player_name()
        player_id = "P00" + str(player + 1)
        new_player = Player(player_id, player_name)
        players.append(new_player)
    return players
    
def run_menu():
    display_main_menu()
    choice = get_menu_choice()
    handle_menu_choice(choice)
        
