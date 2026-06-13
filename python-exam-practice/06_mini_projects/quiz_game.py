# Topic: Quiz game
# Source: TUTORIAL3.py, lines 350-401
# Purpose: Tuples of questions/options, guesses list, score tracking, and percentage calculation.
# Note: Original code/comments preserved. Only this header was added.

# Python Quiz Game

questions = (("What's your name?",  
              "Where are you from?",  
              "what's the name of your pet?", 
              "Are you a goofy person?"))

options = (("A. AYLA", "B. MARIA", "C. BOH", "D. WHY DO YOU CARE?"), 
           ("A. IRAN", "B.  ITALY", "C. GERMANY", "D. GOFFENZOLA"), 
           ("A. PESTE ", "B. BLUB", "C. KHORMA", "D. ADAS"), 
           ("A. MEH ", "B. DEPENDS", "C. chi mikhay", "D. chi mizani"))

answers = ("A", "D", "C", "B")

guesses = []

score = 0

question_num = 0

for question in questions:
    print("-------------------------------------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    
    guess =  input("Enter A, B, C, D\n").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT")
    else:
        print("INCORRECT")
        print(f"{answers[question_num]} is the correct answer")
    question_num += 1

print("-------------------------------------------------")
print("-------------------RESULTS-----------------------")
print("-------------------------------------------------")

print("answers: ",  end="")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses: ", end="")
for guess in guesses:
    print(guess,  end=" ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is {score}%")
