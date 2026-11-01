import random

words = ["python", "computer", "school", "window", "garden", "orange"]
word = random.choice(words)
guessed = []
wrong_letters = []
max_mistakes = 6

print("Hangman")

while True:
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Wrong letters:", " ".join(wrong_letters))
    print("Mistakes left:", max_mistakes - len(wrong_letters))

    if all(letter in guessed for letter in word):
        print("You won!")
        break

    if len(wrong_letters) >= max_mistakes:
        print("You lost. The word was:", word)
        break

    letter = input("Guess a letter: ").lower()

    if len(letter) != 1 or not letter.isalpha():
        print("Enter one letter.")
        continue

    if letter in guessed or letter in wrong_letters:
        print("You already guessed that letter.")
        continue

    if letter in word:
        guessed.append(letter)
        print("Correct!")
    else:
        wrong_letters.append(letter)
        print("Wrong!")
