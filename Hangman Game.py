import random

def play_hangman():
    # Predefined list of 5 words
    words = ["python", "developer", "terminal", "program", "hangman"]
    secret_word = random.choice(words)
    
    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect = 6

    print("--- Welcome to Hangman! ---")

    while incorrect_guesses < max_incorrect:
        # Build display representation with correctly guessed letters and blanks
        display_word = [letter if letter in guessed_letters else "_" for letter in secret_word]
        print(f"\nWord: {' '.join(display_word)}")
        print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")

        # Check win condition
        if "_" not in display_word:
            print(f"\nCongratulations! You guessed the word: '{secret_word}'")
            return

        guess = input("Guess a letter: ").strip().lower()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid alphabetical character.")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.")

    # Lose condition
    print(f"\nGame Over! You ran out of guesses. The word was '{secret_word}'.")

if __name__ == "__main__":
    play_hangman()