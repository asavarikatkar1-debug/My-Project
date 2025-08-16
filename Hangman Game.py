import random

# Predefined list of 5 words
word_list = ["apple", "table", "chair", "plant", "snake"]

# Randomly select a word
word_to_guess = random.choice(word_list)

# Initialize variables
guessed_letters = []
tries_left = 6
display_word = ["_"] * len(word_to_guess)

print("Welcome to Hangman!")
print("Guess the word, one letter at a time.")

# Main game loop
while tries_left > 0 and "_" in display_word:
    print("\nWord:", ' '.join(display_word))
    print("Tries left:", tries_left)
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word_to_guess:
        print("Correct guess!")
        for index, letter in enumerate(word_to_guess):
            if letter == guess:
                display_word[index] = guess
    else:
        print("Wrong guess.")
        tries_left -= 1

# End of game result
if "_" not in display_word:
    print("\nCongratulations! You guessed the word:", word_to_guess)
else:
    print("\nGame over. The word was:", word_to_guess)
