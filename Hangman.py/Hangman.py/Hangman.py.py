import random

words = ["python", "computer", "apple", "program", "keyboard"]

word = random.choice(words)

guessed_letters = []

attempts = 6

print("===== HANGMAN GAME =====")

while attempts > 0:
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Attempts left:", attempts)

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter.")
    elif guess in word:
        guessed_letters.append(guess)
        print("Correct!")
    else:
        guessed_letters.append(guess)
        attempts -= 1
        print("Wrong!")

    completed = True
    for letter in word:
        if letter not in guessed_letters:
            completed = False
            break

    if completed:
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

if attempts == 0:
    print("\n😞 Game Over!")
    print("The correct word was:", word)
