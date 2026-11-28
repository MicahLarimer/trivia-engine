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
        
def run_menu():
    display_main_menu()
    choice = get_menu_choice()
    handle_menu_choice(choice)
    
run_menu()