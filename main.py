from menu import display_main_menu, get_menu_choice, get_player_name, get_category_choice, get_difficulty_choice, get_player_count, get_players
from game import run_game
from player import Player

def main():
    display_main_menu()
    choice = get_menu_choice()
    if choice == "1":
        player_count = get_player_count()
        players = get_players(player_count)
        selected_category = get_category_choice()
        selected_difficulty = get_difficulty_choice()
        
        run_game(players,selected_category, selected_difficulty)
    elif choice == "2":
         print("Leaderboard coming soon!")
    elif choice == "3":
        print("Goodbye!")
if __name__ == "__main__":
    main()
    
