import random

options = ['rock', 'paper', 'scissors']
user_wins = 0
computer_wins = 0
ties = 0
rounds = 0

while True:
    user_choice = input("Choose rock, paper or scissors (or 'quit' to stop): ").lower()
    
    if user_choice == 'quit':
        print("\n--- Game Over ---")
        print("Total rounds:", rounds)
        print("Your wins:", user_wins)
        print("Computer wins:", computer_wins)
        print("Ties:", ties)
        break

    if user_choice not in options:
        print("Invalid input. Try again.")
        continue

    computer_choice = random.choice(options)
    rounds += 1

    print("You chose:", user_choice)
    print("Computer chose:", computer_choice)

    if user_choice == computer_choice:
        print("It's a tie!")
        ties += 1
    elif user_choice == 'rock':
        if computer_choice == 'scissors':
            print("You win!")
            user_wins += 1
        else:
            print("Computer wins!")
            computer_wins += 1
    elif user_choice == 'paper':
        if computer_choice == 'rock':
            print("You win!")
            user_wins += 1
        else:
            print("Computer wins!")
            computer_wins += 1
    elif user_choice == 'scissors':
        if computer_choice == 'paper':
            print("You win!")
            user_wins += 1
        else:
            print("Computer wins!")
            computer_wins += 1

    print(f"Score -> You: {user_wins}, Computer: {computer_wins}, Ties: {ties}, Rounds: {rounds}\n")

