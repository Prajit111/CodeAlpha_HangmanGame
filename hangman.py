"""
CodeAlpha Internship - Task 1: Hangman Game
Concepts: random, while loop, if-else, strings, lists
"""

import random

# Predefined word list (no file/API needed)
WORDS = ["python", "laptop", "garden", "planet", "coffee"]
MAX_WRONG_GUESSES = 6

# Simple ASCII hangman stages (index = number of wrong guesses)
HANGMAN_PICS = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """,
]


def display_word(word, guessed_letters):
    """Return the word with unguessed letters replaced by underscores."""
    display = []
    for letter in word:
        if letter in guessed_letters:
            display.append(letter)
        else:
            display.append("_")
    return " ".join(display)


def play_hangman():
    word = random.choice(WORDS)
    guessed_letters = []      # letters the player has guessed
    wrong_guesses = 0

    print("=" * 45)
    print("         WELCOME TO HANGMAN")
    print("=" * 45)
    print(f"Guess the word one letter at a time.")
    print(f"You have {MAX_WRONG_GUESSES} incorrect guesses allowed.\n")

    while wrong_guesses < MAX_WRONG_GUESSES:
        # Show current state
        print(HANGMAN_PICS[wrong_guesses])
        print("Word:  ", display_word(word, guessed_letters))
        print("Wrong guesses left:", MAX_WRONG_GUESSES - wrong_guesses)
        print("Letters guessed:", ", ".join(sorted(guessed_letters)) if guessed_letters else "(none)")

        # Check win condition
        if all(letter in guessed_letters for letter in word):
            print("\n🎉 Congratulations! You guessed the word:", word.upper())
            return

        # Get player input
        guess = input("\nGuess a letter: ").strip().lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("⚠  Please enter a single alphabet letter.\n")
            continue

        if guess in guessed_letters:
            print(f"⚠  You already guessed '{guess}'. Try a different letter.\n")
            continue

        guessed_letters.append(guess)

        # Check correctness
        if guess in word:
            print(f"✅ Good guess! '{guess}' is in the word.\n")
        else:
            wrong_guesses += 1
            print(f"❌ Wrong! '{guess}' is not in the word.\n")

    # Player ran out of guesses
    print(HANGMAN_PICS[wrong_guesses])
    print("\n💀 Game Over! The word was:", word.upper())


if __name__ == "__main__":
    play_hangman()