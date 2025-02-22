# Sample questions and answers
qa_data = (
    "What is the capital of France?",
    "What is 5 + 7?",
    "Who wrote 'Hamlet'?",
    "What is the boiling point of water in Celsius?",
    "What is the largest planet in our solar system?"
)
options = (("A. Paris", "B. London", "C. Rome", "D. Berlin"),
    ("A. 12", "B. 10", "C. 14", "D. 15"),
    ("A. William Shakespeare", "B. Mark Twain", "C. Jane Austen", "D. Charles Dickens"),
    ("A. 100", "B. 0", "C. 50", "D. 212"),
    ("A. Jupiter", "B. Mars", "C. Earth", "D. Venus"))

answers = ("C" , "B" , "D" , "A" , "A")

q_number = 0
score = 0
guesses = []

for x in qa_data:
    print("--------------------------------------------------------")
    print(x)
    for z in options[q_number]:
        print(z)

    guess = input("Your guess: ").upper()
    guesses.append(guess)
    if guess == answers[q_number]:
        print("Congratulations")
        score += 1
    else:
        print("Sorry")    
    q_number += 1
print("--------------------------------------------------------")
print("\tResult:")
print("--------------------------------------------------------")

print("answer:" , end=" ")

for x in answers:
    print(x ,  end=" ")
print("\nguesses:" , end=" ")

for x in guesses:
    print(x ,  end=" ")
score =int((score / len(qa_data)) * 100) 
print("\nscore:", score , "%")







