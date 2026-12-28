import random


CHOICES = ("rock", "paper", "scissors")
BEATS = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}


def play_round(user_choice):
    """Determine the result of one Rock-Paper-Scissors round."""
    if not isinstance(user_choice, str):
        raise ValueError("Choice must be rock, paper, or scissors.")

    normalized_choice = user_choice.strip().lower()
    if normalized_choice == "scissor":
        normalized_choice = "scissors"

    if normalized_choice not in CHOICES:
        raise ValueError("Choice must be rock, paper, or scissors.")

    computer_choice = random.choice(CHOICES)
    if normalized_choice == computer_choice:
        result = "tie"
    elif BEATS[normalized_choice] == computer_choice:
        result = "win"
    else:
        result = "lose"

    return {
        "userChoice": normalized_choice,
        "computerChoice": computer_choice,
        "result": result,
    }


def game_logic():
    """Run repeated Rock-Paper-Scissors rounds and return the final score."""
    wins = 0
    losses = 0
    ties = 0

    print("Rock, paper, scissors!")
    print("Enter rock, paper, or scissors. Enter quit to stop.")

    while True:
        try:
            user_choice = input("Your choice: ").strip().lower()
        except EOFError:
            break

        if user_choice in ("quit", "exit", "q"):
            break

        if user_choice == "scissor":
            user_choice = "scissors"

        if user_choice not in CHOICES:
            print("Invalid choice. Please enter rock, paper, or scissors.")
            continue

        computer_choice = random.choice(CHOICES)
        print(f"Computer chose: {computer_choice}")

        if user_choice == computer_choice:
            ties += 1
            print("It's a tie!")
        elif BEATS[user_choice] == computer_choice:
            wins += 1
            print("You win!")
        else:
            losses += 1
            print("You lose!")

    return f"Final score - You: {wins}, Computer: {losses}, Ties: {ties}"


if __name__ == "__main__":
    print(game_logic())
