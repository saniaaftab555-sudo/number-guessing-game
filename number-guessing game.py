import random

# Computer picks a random number between 1 and 100
secret_number = random.randint(1, 100)
attempts = 0

print("Welcome to the Number Guessing Game!")
print("I have picked a number between 1 and 100.")

while True:
    user_input = input("Enter your guess: ")

    # Make sure the user typed a number
    try:
        guess = int(user_input)
    except ValueError:
        print("Please enter a valid number.")
        continue

    attempts += 1

    if guess > secret_number:
        print("Too High!")
    elif guess < secret_number:
        print("Too Low!")
    else:
        print("Congratulations! You guessed the correct number.")
        print("Total attempts:", attempts)
        break
