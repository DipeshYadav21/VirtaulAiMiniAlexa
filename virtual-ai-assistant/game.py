"""Number guessing game."""

import random


def play_guessing_game():
    """Let the user guess a number from 1 to 20 in at most five attempts."""
    secret_number = random.randint(1, 20)
    attempts = 5

    print("Assistant: I'm thinking of a number between 1 and 20.")
    print(f"Assistant: You have {attempts} tries.")

    for attempt in range(1, attempts + 1):
        try:
            guess = int(input(f"Guess {attempt}/{attempts}: "))
        except ValueError:
            print("Assistant: Please enter a whole number.")
            continue

        if not 1 <= guess <= 20:
            print("Assistant: Choose a number from 1 to 20.")
        elif guess == secret_number:
            print(f"Assistant: Correct! You guessed it in {attempt} attempt(s).")
            return
        elif guess < secret_number:
            print("Assistant: Try a higher number.")
        else:
            print("Assistant: Try a lower number.")

    print(f"Assistant: Game over! The number was {secret_number}.")
