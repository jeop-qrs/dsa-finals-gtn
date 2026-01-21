import random # For random number generation
import os # For clearing screen
import time # For time delay

db = [] # Container for game history

# UI for Main menu: Start game, view history, exit
def main():
    while True:
        clr_screen()
        print(f"{"=" * 15}{"NUMGUESS: MAIN MENU":^25}{"=" * 15}") # Prints the main menu
        print("(a) Start Game")
        print("(b) View History")
        print("(c) Exit")
        choice = input("Select an option: ") # Gets user input (a, b, c)
        if choice == "a":
            set_rules()
        elif choice == "b":
            view_attempts()
        elif choice == "c":
            break
        else:
            invalid_input()

# Little function to clear screen
def clr_screen():
    os.system('cls' if os.name == 'nt' else 'clear') # uses 'cls' or 'clear' depending on return value of 'os.name'

# Little function for invalid input on menu-driven selection
def invalid_input():
    print("\nInvalid input. Please try again!\n")
    print("Press Enter to continue...")
    input()

# UI for user to set game rules
def set_rules():
    clr_screen()
    print(f"{"=" * 15}{"NUMGUESS: SET RULES":^25}{"=" * 15}")
    print("Select a number range to guess between: ")
    print("(Leave blank to use default range of min: 1 and max: 100)")
    attempts = 0
    while True:
        min = input("Minimum: ")
        if min == "": # 1st condition: Check if user pressed enter key, therefore setting the minimum to 1
            print("\033[A\033[KMinimum: 1     ") # Uses ANSI escape sequence to move the cursor up and clear the line then print the default value
            min = 1 
            break
        if min.isnumeric(): # 2nd condition: Check if user input is a number
            min = int(min)
            break
        print("Invalid input. Please enter a valid number.") # If two conditions fails, print error message
    while True:
        max = input("Maximum: ")
        if max == "":  # 1st condition: Check if user pressed enter key, therefore setting the maximum to 100
            print("\033[A\033[KMaximum: 100     ") # Uses ANSI escape sequence to move the cursor up and clear the line then print the default value
            max = 100
            break
        if max.isnumeric(): # 2nd condition: Check if user input is a number
            max = int(max)
            if max <= min: # 3rd condition: Check if user input is less than or equal to the minimum
                print(f"Invalid input. Please enter a number greater than to the minimum ({min}).")
                continue # If 3rd condition fails, continue the loop
            break
        print("Invalid input. Please enter a valid number.") # If three conditions fails, print error message
    key = random.randint(min, max) # Generate a random number based on given minimum and maximum
    print("Select the number of attempts to make: ")
    print("(Leave blank for infinite attempts)")
    while True:
        attempts = input("Attempts: ")
        if attempts == "": # 1st condition: Check if user pressed enter key, therefore setting the attempts to infinite
            print("\033[A\033[KAttempts: Infinite    ") # Uses ANSI escape sequence to move the cursor up and clear the line then print the default value
            attempts = -1 # Setting the attempts to -1, which indicates infinite
            break
        if attempts.isnumeric(): # 2nd condition: Check if user input is a number
            attempts = int(attempts)
            if attempts <= 0: # 3rd condition: Check if user input is less than or equal to 0
                print("Invalid input. Please enter a number greater than 0.")
                continue
            break
        print("Invalid input. Please enter a valid number.") # If three conditions fails, print error message
    curr_db = {"min": min, "max": max, "key": key, "max_attempts": attempts} # Saving the game rules preferred by user into a dictionary
    print("\nStarting the game", end="")
    for _ in range(3): # 3 dots animation
        time.sleep(0.5)
        print(".", end="", flush=True) # flush=True is used to push the dot from buffer to screen immediately
    print("")
    play_game(curr_db) # Call play_game function

# UI for user to play the game in loop until game over
def play_game(curr_db):
    guesses = [] # To store user's guesses
    attempts = 0 # Counter for number of attempts
    valid_first_att_flag = True # For first attempt if user's very first input is valid. If became False, the msg "Your first attempt. Goodluck!" will be avoided on next loop
    done_first_att = False # For first attempt if user's very first input is done. If became True and attempt == 0 then user typed enter key, display "No input is invalid. Try again!"
    while True:
        clr_screen()
        curr_db["guesses"] = guesses # For each loop, update user's guess
        curr_db["att_count"] = attempts # For each loop, update how many attempts taken
        if curr_db["max_attempts"] != -1 and attempts == curr_db["max_attempts"]: # Checks if user is out of attempts
            game_over(curr_db) # Call game_over function if user lose
            break
        print(f"{"=" * 15}{"NUMGUESS: PLAYING":^25}{"=" * 15}")
        print(f"Guesses so far: {guesses}") # Displays user's guesses
        print(f"Range: {curr_db['min']} - {curr_db['max']}") # Displays the range of numbers to guess
        label_attempts = "Infinite attempts" if curr_db["max_attempts"] == -1 else f"{curr_db["max_attempts"] - attempts} Left" # Determines if user has infinite attempts or finite attempts
        print(f"Attempt #{attempts + 1:<3} | {label_attempts:<10}") # Displays how many attempts left or if user has infinite attempts
        if done_first_att or attempts > 0: # Checks if user hasn't made the very first attempt yet or has already made the very first attempt
            if guess == "":
                guess = "No input"
                hint = "invalid"
        if attempts == 0 and valid_first_att_flag: # Checks if user hasn't made the very first attempt yet
            msg = "Your first attempt. Goodluck!"
            print(msg)
        else: # If user has already made the very first attempt
            print(f"{guess} is {hint}. Try again!") # Displays the previous input [guess] and what's wrong with it [hint]
        guess = input("Guess: ") # Prompt message to get user's guess
        if not guess.isnumeric(): # Checks if user input is a number
            valid_first_att_flag = False # Setting valid_first_att_flag to False because user's very first input is invalid
            done_first_att = True # Setting done_first_att to True because user's very first input is done
            hint = "not a number"
            continue # Skips the rest of the loop
        guess = int(guess)
        if guess < curr_db["min"] or guess > curr_db["max"]: # Checks if user input is out of range 
            valid_first_att_flag = False # Setting valid_first_att_flag to False because user's very first input is invalid, therefore skipping attempt's increment by 1 and storing the user's invalid guess
            hint = "out of range"
            continue # Skips the rest of the loop
        attempts += 1 # Increments the attempt's counter because user's input is integer and within range
        guesses.append(guess) # Adds user's guess to the list
        if guess < curr_db["key"]: # Checks if user input is too lowp
            valid_first_att_flag = False # Setting valid_first_att_flag to False so for next loop, code will skip the "Your first attempt. Goodluck!" message
            hint = "too low"
        elif guess > curr_db["key"]: # Checks if user input is too high
            valid_first_att_flag = False # Setting valid_first_att_flag to False so for next loop, code will skip the "Your first attempt. Goodluck!" message
            hint = "too high"
        else: # If two conditions above fails, the user input is correct and game is over with a win
            curr_db["att_count"] += 1 # Increments the attempt's counter because the code will exit the next loop, which causes to att_count not being incremented for final attempt
            game_over(curr_db)
            break
    db.append(curr_db) # THe game is over and update game history

# UI for game over: display final details
def game_over(curr_db):
    clr_screen()
    print(f"{"=" * 15}{"NUMGUESS: GAME OVER":^25}{"=" * 15}")
    label = "won" if curr_db["key"] in curr_db["guesses"] else "lose" # Determines if user won or lose by finding if key is in user's guesses
    print(f"You {label}! Here's the final details: ") # Displays if user won or lose
    print(f"Key (to be guessed): {curr_db['key']}") # Displays the key to be guessed
    print(f"Attempts: {curr_db['att_count']}") # Displays final count of attempts
    print(f"Guesses: {curr_db['guesses']}") # Displays the overall list of user's guesses
    input("Press Enter to go back...")

# UI for user to view previous attempts/games
def view_attempts():
    if not db: # Checks if game history is empty
        print("No attempts found.")
        input("Press Enter to go back...")
        return
    clr_screen()
    print(f"{"=" * 15}{"NUMGUESS: ATTEMPTS":^25}{"=" * 15}")
    for i, attempt in enumerate(db, 1): # Prints game history
        print(f"Attempt #{i:<2} | Result: {'Victory' if attempt['key'] in attempt['guesses'] else 'Defeat':<8} | Range: {attempt['min']} - {attempt['max']:<5d} | Max attempts: {attempt['max_attempts'] if attempt['max_attempts'] != -1 else 'Infinite':<9} | Attempts: {attempt['att_count']:<3} | Key: {attempt['key']:<3} | Guesses: {attempt['guesses']}")
    print("Press Enter to go back...")
    input()

if __name__ == "__main__": 
    main()