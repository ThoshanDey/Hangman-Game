import random

# List of predefined words
words = ["python", "banana", "laptop", "garden", "rocket"]

# Randomly choose a word
secret_word = random.choice(words)

# Create a list of underscores
display_word = ["_"] * len(secret_word)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
attempts_left = 6

print("=== Welcome to Hangman ===")
print("Guess the word one letter at a time.")
print(f"You have {attempts_left} incorrect guesses.\n")

# Game loop
while attempts_left > 0 and "_" in display_word:

    # Display current progress
    print("Word:", " ".join(display_word))
    print("Guessed letters:", ", ".join(guessed_letters))
    print("Attempts left:", attempts_left)

    # Get user input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.\n")
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.\n")
        continue

    # Add guess to guessed letters list
    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in secret_word:
        print("Correct guess!")

        # Reveal all occurrences of the guessed letter
        for index in range(len(secret_word)):
            if secret_word[index] == guess:
                display_word[index] = guess

    else:
        print("Wrong guess!")
        attempts_left -= 1

    print()

# End of game
if "_" not in display_word:
    print("Congratulations! You guessed the word:")
    print(secret_word)
else:
    print("Game Over!")
    print("The correct word was:", secret_word)