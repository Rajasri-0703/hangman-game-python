import random

# List of 5 predefined words
words = ["python", "computer", "program", "keyboard", "internet"]

word = random.choice(words)   # pick a random word
guessed = []                  # letters already guessed
wrong = 0                     # number of wrong guesses
max_wrong = 6

print("Welcome to Hangman!")

while wrong < max_wrong:
    # Show the word, with _ for letters not guessed yet
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
    print("\nWord:", display)

    # Player wins if no blanks are left
    if "_" not in display:
        print("You win! The word was:", word)
        break

    print("Guessed letters:", ", ".join(guessed))
    print("Chances left:", max_wrong - wrong)
    guess = input("Guess a letter: ").lower()

    # Check the input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
    elif guess in guessed:
        print("You already guessed that letter.")
    else:
        guessed.append(guess)
        if guess in word:
            print("Correct!")
        else:
            wrong += 1
            print("Wrong!")
else:
    # Runs only when all 6 chances are used
    print("\nGame over! The word was:", word)
