import random
from Day7_modules.hangman_words import word_list


def start_game(word_list):
    # Generate a random word from the list
    word = random.choice(word_list)

    # Generate as many blanks as there are letters in the word
    count_blanks = len(word)
    placeholder = "_" * count_blanks
    print(placeholder)

    return word, placeholder


def validate_guess(letter):
    if letter in [chr(i) for i in range(ord("a"), ord("z") + 1)]:
        return True
    else:
        print("Invalid guess: it must be a letter.")
        return False


# Play Hangman
word_list = word_list

word, placeholder = start_game(word_list)

# There are 6 steps in Hangman (head, torso, 2 arms & 2 legs)
lives = 6
print(f"You have {lives} lives.")

# Keep track of the user's guesses
guess_list = []

while "_" in placeholder and lives > 0:
    # Ask the user to guess a letter
    guess = input("Guess a letter: ").lower()

    # Validate the guess and check it against the word
    if validate_guess(guess):
        if guess not in guess_list:
            guess_list.append(guess)

            for i, letter in enumerate(word):
                if letter == guess:
                    # Convert the placeholder string to a list to update it and then convert it back to string
                    placeholder_list = list(placeholder)
                    placeholder_list[i] = guess
                    placeholder = "".join(placeholder_list)

            if guess in word:
                print(f"\nWord: {placeholder}")

            # If guess was wrong, reduce lives by 1
            if guess not in word:
                lives -= 1
                if lives > 0:
                    print(f"\nLives remaining: {lives}")

        else:
            print(f"You have already guessed {guess}. Try again.")

if placeholder == word:
    print("You won!")
else:
    print("You lost. You ran out of lives.")
