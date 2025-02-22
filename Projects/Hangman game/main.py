import random
from nltk.corpus import words

# Download the word list from NLTK
import nltk
nltk.download('words')

# Get the list of words
words = words.words()


# Dictionary of key:
# For in incorrect guess
hangman_art = { 0 : ("   "
                    ,"   "
                    ,"   "),
                1 : (" o "
                    ,"   "
                    ,"   "),
                2 : (" o ",
                     " | ",
                     "   "),
                3 : (" o ",
                     "/| ",
                     "   "),
                4 : (" o ",
                     "/|\\",
                     "   "),
                5 : (" o ",
                     "/|\\",
                     "/  "),
                6 : (" o ",
                     "/|\\", 
                     "/ \\")}

def display_man(wrong_guesses):
    print("*******************************************")
    for line in hangman_art[wrong_guesses]:
        print(line)
    print("*******************************************")

def display_hint(hint) :
    print(" ".join(hint))


def display_answer(answer) :
    print(" ".join(answer))

def main():
    answer = random.choice(words)
    hint = [" _ "] * len(answer)
    wrong_guesses = 0
    guessed_letters = set()
    is_running = True

    while is_running:
        display_man(wrong_guesses)
        display_hint(hint)
        print()
        guess = input("Enter a letter = ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid.")
            continue 

        if guess in guessed_letters:
            print("You've already guessed this letter.")
            continue
        guessed_letters.add(guess)

        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        else:
            wrong_guesses += 1
        
        if " _ " not in hint:
            display_man(wrong_guesses)
            display_answer(answer)
            print("Congratulations! You've guessed the word correctly.")
            is_running = False

        elif wrong_guesses >= len(hangman_art) - 1:
            display_man(wrong_guesses)
            print(f"You've lost! The word was: {answer}")
            is_running = False

if __name__ == "__main__":
    main()


