import random

choices = { 1: "Rock", 2: "Paper", 3: "Scissors" }
computer_choice = random.choice(list(choices.keys()))

your_choice = input("Enter your choice (1 for Rock, 2 for Paper, 3 for Scissors): ")

if your_choice.isdigit() and int(your_choice) in choices:
    your_choice = int(your_choice)
    print(f"You chose: {choices[your_choice]}")
    print(f"Computer chose: {choices[computer_choice]}")

    if your_choice == computer_choice:
        print("It's a tie!")
    elif (your_choice == 1 and computer_choice == 3) or (your_choice == 2 and computer_choice == 1) or (your_choice == 3 and computer_choice == 2):
        print("You win!")
    else:
        print("Computer wins!")

