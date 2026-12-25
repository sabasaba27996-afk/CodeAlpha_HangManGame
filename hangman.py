"""Text-based Hangman game (CodeAlpha Task 1)."""
import random

WORDS = ["python", "laptop", "coding", "server", "button"]
MAX_WRONG = 6


def get_guess(guessed):
    """Ask until the player enters one new letter."""
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
        elif guess in guessed:
            print("You already guessed that letter.")
        else:
            return guess


def play():
    word = random.choice(WORDS)
    guessed = []
    wrong = 0
    print("=== HANGMAN ===")

    while wrong < MAX_WRONG:
        display = " ".join(c if c in guessed else "_" for c in word)
        print(f"\nWord: {display}")
        print(f"Guessed: {', '.join(guessed) or '-'} | Chances left: {MAX_WRONG - wrong}")

        guess = get_guess(guessed)
        guessed.append(guess)

        if guess not in word:
            wrong += 1
            print("Wrong guess!")
        elif all(c in guessed for c in word):
            print(f"\nYou won! The word was '{word}'.")
            return

    print(f"\nGame over! The word was '{word}'.")


if __name__ == "__main__":
    play()
