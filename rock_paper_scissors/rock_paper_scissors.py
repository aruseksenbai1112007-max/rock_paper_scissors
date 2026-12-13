"""
Rock, Paper, Scissors - console game
Final project, Beginner level
Python 3, standard library only (random, json, os, datetime)
"""

import random
import json
import os
from datetime import datetime

# ---------- Constants (data structures) ----------

# List of all possible moves
MOVES = ["rock", "paper", "scissors"]

# Dictionary: which move beats which (key beats value)
BEATS = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}

# Dictionary: short inputs that the user can type
SHORTCUTS = {
    "1": "rock", "r": "rock", "rock": "rock",
    "2": "paper", "p": "paper", "paper": "paper",
    "3": "scissors", "s": "scissors", "scissors": "scissors",
}

SAVE_FILE = "rps_data.json"


# ---------- Input helpers (validation) ----------

def ask_name():
    """Ask the player's name until it is not empty."""
    while True:
        name = input("Enter your name: ").strip()
        if name == "":
            print("Name cannot be empty. Please try again.")
        elif len(name) > 20:
            print("Name is too long (max 20 characters).")
        else:
            return name


def ask_number(prompt, min_value, max_value):
    """Ask for a whole number in the range [min_value, max_value]."""
    while True:
        text = input(prompt).strip()
        if not text.isdigit():
            print("Please enter a whole number.")
            continue
        number = int(text)
        if number < min_value or number > max_value:
            print(f"Number must be between {min_value} and {max_value}.")
            continue
        return number


def ask_move():
    """Ask the player for a move. Returns 'rock', 'paper' or 'scissors'."""
    while True:
        print("Choose: 1) Rock  2) Paper  3) Scissors")
        text = input("Your move: ").strip().lower()
        if text in SHORTCUTS:
            return SHORTCUTS[text]
        print("Wrong input. Type 1, 2, 3 or r, p, s.")


# ---------- Game logic ----------

def computer_move():
    """The computer chooses a random move."""
    return random.choice(MOVES)


def decide_winner(player, computer):
    """Return 'player', 'computer' or 'draw'."""
    if player == computer:
        return "draw"
    if BEATS[player] == computer:
        return "player"
    return "computer"


def play_round(round_number):
    """Play one round and return a dictionary with the result."""
    print(f"\n--- Round {round_number} ---")
    player = ask_move()
    computer = computer_move()
    result = decide_winner(player, computer)

    print(f"You chose: {player}")
    print(f"Computer chose: {computer}")
    if result == "draw":
        print("It's a draw!")
    elif result == "player":
        print(f"You win this round! {player} beats {computer}.")
    else:
        print(f"Computer wins this round! {computer} beats {player}.")

    return {"player": player, "computer": computer, "result": result}


def play_match(data):
    """Play a match of several rounds and save the result into history."""
    rounds = ask_number("How many rounds? (1-10): ", 1, 10)
    player_score = 0
    computer_score = 0

    for i in range(1, rounds + 1):
        round_info = play_round(i)
        if round_info["result"] == "player":
            player_score += 1
        elif round_info["result"] == "computer":
            computer_score += 1
        # count which moves the player uses
        data["move_count"][round_info["player"]] += 1
        print(f"Score: You {player_score} - {computer_score} Computer")

    # decide who won the whole match
    if player_score > computer_score:
        winner = "player"
        data["stats"]["wins"] += 1
        print("\n*** You won the match! ***")
    elif computer_score > player_score:
        winner = "computer"
        data["stats"]["losses"] += 1
        print("\n*** Computer won the match. ***")
    else:
        winner = "draw"
        data["stats"]["draws"] += 1
        print("\n*** The match is a draw. ***")

    # add the match to history (list of dictionaries)
    data["history"].append({
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "rounds": rounds,
        "player_score": player_score,
        "computer_score": computer_score,
        "winner": winner,
    })


# ---------- Statistics and history ----------

def show_statistics(data):
    """Print wins, losses, draws, win rate and favourite move."""
    stats = data["stats"]
    total = stats["wins"] + stats["losses"] + stats["draws"]
    print(f"\n=== Statistics for {data['name']} ===")
    if total == 0:
        print("No matches played yet.")
        return
    win_rate = stats["wins"] / total * 100
    print(f"Matches played: {total}")
    print(f"Wins: {stats['wins']}  Losses: {stats['losses']}  Draws: {stats['draws']}")
    print(f"Win rate: {win_rate:.1f}%")

    # find the move used most often (simple search for maximum)
    favourite = MOVES[0]
    for move in MOVES:
        if data["move_count"][move] > data["move_count"][favourite]:
            favourite = move
    print(f"Your favourite move: {favourite} "
          f"({data['move_count'][favourite]} times)")


def show_history(data):
    """Print all matches from the history list."""
    print("\n=== Match history ===")
    if len(data["history"]) == 0:
        print("History is empty.")
        return
    for number, match in enumerate(data["history"], start=1):
        print(f"{number}. {match['date']} | {match['rounds']} rounds | "
              f"{match['player_score']}:{match['computer_score']} | "
              f"winner: {match['winner']}")


def search_history(data):
    """Find all matches with a chosen result (basic linear search)."""
    print("Search matches by result: 1) won  2) lost  3) draw")
    choice = ask_number("Your choice: ", 1, 3)
    target = {1: "player", 2: "computer", 3: "draw"}[choice]

    found = []
    for match in data["history"]:
        if match["winner"] == target:
            found.append(match)

    if len(found) == 0:
        print("No matches found.")
    else:
        print(f"Found {len(found)} match(es):")
        for match in found:
            print(f"- {match['date']}: {match['player_score']}:"
                  f"{match['computer_score']}")


def show_rules():
    """Print the rules of the game."""
    print("\n=== Rules ===")
    for winner, loser in BEATS.items():
        print(f"{winner.capitalize()} beats {loser}.")
    print("Same moves = draw. The player with more round wins takes the match.")


# ---------- Saving and loading (JSON file) ----------

def new_data(name):
    """Create an empty data dictionary for a new player."""
    return {
        "name": name,
        "stats": {"wins": 0, "losses": 0, "draws": 0},
        "move_count": {"rock": 0, "paper": 0, "scissors": 0},
        "history": [],
    }


def save_data(data):
    """Save all data to a JSON file."""
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        print("Data saved.")
    except OSError:
        print("Error: could not save the file.")


def load_data(name):
    """Load data from the JSON file. If there is a problem, start fresh."""
    if not os.path.exists(SAVE_FILE):
        return new_data(name)
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
        if data.get("name") != name:
            print("Saved data belongs to another player. Starting new profile.")
            return new_data(name)
        print("Your previous results were loaded.")
        return data
    except (json.JSONDecodeError, OSError, KeyError):
        print("Save file is damaged. Starting new profile.")
        return new_data(name)


# ---------- Main menu ----------

def show_menu():
    """Print the main menu."""
    print("\n========== MENU ==========")
    print("1. Play a match")
    print("2. Show statistics")
    print("3. Show match history")
    print("4. Search history")
    print("5. Rules")
    print("6. Reset statistics")
    print("7. Save and exit")


def main():
    """Main program loop."""
    print("Welcome to Rock, Paper, Scissors!")
    name = ask_name()
    data = load_data(name)

    while True:
        show_menu()
        choice = ask_number("Choose an option (1-7): ", 1, 7)
        if choice == 1:
            play_match(data)
        elif choice == 2:
            show_statistics(data)
        elif choice == 3:
            show_history(data)
        elif choice == 4:
            search_history(data)
        elif choice == 5:
            show_rules()
        elif choice == 6:
            answer = input("Are you sure? (y/n): ").strip().lower()
            if answer == "y":
                data = new_data(name)
                print("Statistics reset.")
        elif choice == 7:
            save_data(data)
            print(f"Goodbye, {name}!")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram stopped by user.")
