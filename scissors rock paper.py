import random

def is_win(player, opponent):
    return (player == 'R' and opponent == 'S') or (player == 'S' and opponent == 'P') or (player == 'P' and opponent == 'R')

def play():
    print("Choose S, R or P")
    print("S = Scissors")
    print("R = Rock")
    print("P = Paper")
    print("E = Exit")

    USER = input("Your choice: ").upper()

    if USER == "E":
        return "EXIT"

    BOT = random.choice(['R', 'P', 'S'])

    names = {'R': 'Rock', 'P': 'Paper', 'S': 'Scissors'}

    print(f"You chose {names.get(USER, 'Invalid')}")
    print(f"Bot chose {names[BOT]}")

    if USER not in ['R', 'P', 'S']:
        return "Invalid choice!"

    if USER == BOT:
        return "Its a TIE!"

    if is_win(USER, BOT):
        return "You WON!"

    return "You LOST!"


while True:
    result = play()
    if result == "EXIT":
        print("Good Game GG!")
        break

    print(result)
    print("-" * 30)
    print("\n" * 2)
