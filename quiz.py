 # QUIZ APPLICATION

print("================================")
print("       WELCOME TO QUIZ")
print("================================")

name = input("Enter your name: ")

score = 0

questions = [
    {
        "question": "1. Which language is used for Python programming?",
        "options": ["A. HTML", "B. Python",
                    "C. CSS", "D. SQL"],
        "answer": "B"
    },
    {
        "question": "2. Who developed Python?",
        "options": ["A. Dennis Ritchie",
                    "B. James Gosling",
                    "C. Guido van Rossum",
                    "D. Charles Babbage"],
        "answer": "C"  
    },
    {
        "question": "3. Which function is used to display output?",
        "options": ["A. input()", "B. print()",
                    "C. type()", "D. int()"],
        "answer": "B"
    },
    {
        "question": "4. Which symbol is used for multiplication?",
        "options": ["A. +", "B. -",
                    "C. *", "D. /"],
        "answer": "C"
    },
    {
        "question": "5. Which data type stores whole numbers?",
        "options": ["A. float", "B. int",
                    "C. str", "D. bool"],
        "answer": "B"
    }
]

for q in questions:

    print("\n", q["question"])

    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ")
    user_answer = user_answer.upper()

    if user_answer == q["answer"]:
        print("Correct Answer!")
        score += 1

    else:
        print("Wrong Answer!")
        print("Correct answer is:", q["answer"])

print("\n================================")
print("           QUIZ RESULT")
print("================================")

print("Student Name:", name)
print("Total Questions:", len(questions))
print("Correct Answers:", score)
print("Wrong Answers:", len(questions) - score)

percentage = (score / len(questions)) * 100

print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Result: Excellent!")

elif percentage >= 50:
    print("Result: Good!")

else:
    print("Result: Need More Practice!")

print("================================")
print("       THANK YOU FOR PLAYING")
print("================================")