import random 

print("Welcome to the number guessing game!")
print("I'm thinking of a number between 1 and 100.")
number_to_guess = random.randint(1,100)
tries = 0

while True:
    tries = tries + 1
    guess = int(input("Take a guess: "))
    if guess == number_to_guess:
        print(f"Congratulations! You guessed the number in {tries} tries!")
        break           
    elif guess < number_to_guess:
        print("Your guess is too low. Try again!")
    else:
        print("Your guess is too high. Try again!")
        