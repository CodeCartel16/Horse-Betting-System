from colorama import Fore, init
init(autoreset=True)

import random
import json
from models import Bet

bets = []
leaderboard = {}
session_active = False

balance = 0

# ---------------- STATS ----------------
wins = 0
losses = 0

# ---------------- RACE CARD ----------------
race_horses = [
    (Fore.CYAN + "Thunder Storm", 2.0),
    (Fore.CYAN + "Black Arrow", 3.5),
    (Fore.CYAN + "Midnight King", 1.8),
    (Fore.CYAN + "Desert Wind", 5.0)
]

# ---------------- SESSION ----------------
def start_session():
    global session_active, bets, balance, wins, losses

    session_active = True
    bets = []
    wins = 0
    losses = 0

    while True:
        try:
            balance = float(input(Fore.YELLOW + "Enter your balance: "))

            if balance <= 0:
                print(Fore.RED + "Balance must be greater than 0!")
                continue

            break

        except ValueError:
            print(Fore.YELLOW + "Please enter a valid balance")

    print(Fore.GREEN + f"Session started! Balance: {balance}")

# ---------------- SHOW RACE ----------------
def show_race():
    print(Fore.CYAN + "\n=== TODAY'S RACE ===")
    for i, (horse, odds) in enumerate(race_horses, 1):
        print(f"{i}. {horse} (odds: {odds})")

# ---------------- PLACE BET ----------------
def place_bet():
    global balance

    show_race()

    print("---------------------------")
    print(Fore.GREEN + "Current balance: ", balance)

    try:
        choice = int(input(Fore.YELLOW + "Choose horse number: ")) - 1
        amount = float(input(Fore.GREEN + "Enter bet amount: "))

    except ValueError:
        print(Fore.RED + "Invalid input!")
        return

    if choice < 0 or choice >= len(race_horses):
        print(Fore.RED + "Invalid horse selection!")
        return

    if amount > balance:
        print(Fore.RED + "Not enough balance!")
        return

    horse, odds = race_horses[choice]

    balance -= amount

    bet = Bet(horse, amount, odds)
    bets.append(bet)

    print(Fore.GREEN + f"Bet placed on {horse}!")

# ---------------- VIEW BETS ----------------
def view_bets():
    if not bets:
        print(Fore.RED + "No bets!")
        return

    for b in bets:
        b.show_info()

# ---------------- RUN RACE ----------------
def run_race():
    global balance, leaderboard, wins, losses

    if not bets:
        print(Fore.RED + "No bets placed!")
        return

    horses = [b.horse for b in bets]
    winner = random.choice(horses)

    print(Fore.CYAN + f"\nWinner: {winner}")

    for b in bets:
        b.calculate_result(winner)
        b.show_info()

        balance += b.profit

        # leaderboard update
        if b.horse not in leaderboard:
            leaderboard[b.horse] = 0

        leaderboard[b.horse] += b.profit

        # ---------------- STATS ----------------
        if b.result == "win":
            wins += 1
        else:
            losses += 1

    bets.clear()

    print(Fore.GREEN + f"\nNew balance: {balance}")

# ---------------- LEADERBOARD ----------------
def show_leaderboard():
    print(Fore.YELLOW + "\nLeaderboard:")

    if not leaderboard:
        print(Fore.RED + "No data yet!")
        return

    sorted_board = sorted(leaderboard.items(), key=lambda x: x[1], reverse=True)

    for i, (horse, profit) in enumerate(sorted_board, 1):
        print(f"{i}. {horse} → {profit}")

# ---------------- STATS ----------------
def show_stats():
    total = wins + losses

    print(Fore.YELLOW + "\n=== STATISTICS ===")

    if total == 0:
        print("No bets yet.")
        return

    win_rate = (wins / total) * 100

    print(f"Wins   : {wins}")
    print(f"Losses : {losses}")
    print(f"Win %  : {win_rate:.2f}%")

# ---------------- SAVE DATA ----------------
def save_data():
    data = {
        "bets": [b.to_dict() for b in bets],
        "leaderboard": leaderboard,
        "balance": balance,
        "wins": wins,
        "losses": losses
    }

    with open("bets.json", "w") as f:
        json.dump(data, f, indent=4)

# ---------------- END SESSION ----------------
def end_session():
    global session_active

    save_data()
    session_active = False

    print(Fore.YELLOW + "Session ended!")
    print(Fore.GREEN + f"Final balance: {balance}")

# ---------------- MENU ----------------
def menu():
    while True:
        print(Fore.YELLOW + "\n== Betting System ==")
        print("1. Place bet")
        print("2. View bets")
        print("3. Run race")
        print("4. Leaderboard")
        print("5. Statistics")
        print("6. End session")
        print("7. Exit")

        choice = input("Choose: ")

        if choice == "1":
            place_bet()

        elif choice == "2":
            view_bets()

        elif choice == "3":
            run_race()

        elif choice == "4":
            show_leaderboard()

        elif choice == "5":
            show_stats()

        elif choice == "6":
            end_session()

        elif choice == "7":
            print(Fore.YELLOW + "Business concluded!")
            break

        else:
            print(Fore.RED + "Invalid choice!")

start_session()
menu()