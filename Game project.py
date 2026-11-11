# game Project 8 : Multiple Choice Quiz Game
# Using Lists and Dictionaries

import random

questions = [
    {
        "question": "What is Python?",
        "options": [
            "A. Operating System",
            "B. Programming Language",
            "C. Web Browser",
            "D. Database"
        ],
        "answer": "B"
    },
    {
        "question": "Which data type stores multiple values?",
        "options": [
            "A. Integer",
            "B. Float",
            "C. List",
            "D. Boolean"
        ],
        "answer": "C"
    },
    {
        "question": "Which symbol is used for a dictionary?",
        "options": [
            "A. []",
            "B. ()",
            "C. <>",
            "D. {}"
        ],
        "answer": "D"
    },
    {
        "question": "Which keyword defines a function in Python?",
        "options": [
            "A. def",
            "B. class",
            "C. import",
            "D. return"
        ],
        "answer": "A"
    },
    {
        "question": "Which method adds an item to a list?",
        "options": [
            "A. remove()",
            "B. append()",
            "C. clear()",
            "D. pop()"
        ],
        "answer": "B"
    },
    {
        "question": "Which data type stores True or False?",
        "options": [
            "A. String",
            "B. Integer",
            "C. Boolean",
            "D. List"
        ],
        "answer": "C"
    },
    {
        "question": "How do you access the first item in a list?",
        "options": [
            "A. list[1]",
            "B. list[0]",
            "C. list[-2]",
            "D. list[2]"
        ],
        "answer": "B"
    },
    {
        "question": "Which function displays output?",
        "options": [
            "A. input()",
            "B. print()",
            "C. type()",
            "D. len()"
        ],
        "answer": "B"
    },
    {
        "question": "Which method removes an item from a dictionary?",
        "options": [
            "A. append()",
            "B. insert()",
            "C. pop()",
            "D. extend()"
        ],
        "answer": "C"
    },
    {
        "question": "Which loop is used to repeat code?",
        "options": [
            "A. if",
            "B. else",
            "C. for",
            "D. def"
        ],
        "answer": "C"
    }
]


def play_quiz():
    score = 0
    total = len(questions)

    quiz_questions = questions.copy()
    random.shuffle(quiz_questions)

    print("\n" + "=" * 45)
    print("       WELCOME TO QUIZ GAME")
    print("=" * 45)

    name = input("\nEnter your name: ")

    for number, q in enumerate(quiz_questions, start=1):

        print("\n" + "-" * 45)
        print(f"Question {number} of {total}")
        print(q["question"])

        for option in q["options"]:
            print(option)

        while True:
            user_answer = input(
                "\nChoose your answer (A/B/C/D): "
            ).strip().upper()

            if user_answer in ["A", "B", "C", "D"]:
                break
            else:
                print("Invalid choice! Please choose A, B, C or D.")

        if user_answer == q["answer"]:
            print("Correct Answer!")
            score += 1
        else:
            print("Wrong Answer!")
            print("Correct answer:", q["answer"])

        print("Your Score:", score)

    percentage = (score / total) * 100

    print("\n" + "=" * 45)
    print("             QUIZ RESULT")
    print("=" * 45)

    print("Player Name:", name)
    print("Total Questions:", total)
    print("Correct Answers:", score)
    print("Wrong Answers:", total - score)
    print(f"Percentage: {percentage:.1f}%")

    if percentage >= 80:
        print("Excellent Performance!")
    elif percentage >= 50:
        print("Good Job! Keep Practicing.")
    else:
        print("Keep Learning and Try Again!")

    print("=" * 45)


while True:

    play_quiz()

    again = input("\nDo you want to play again? (yes/no): ")

    if again.strip().lower() != "yes":
        print("\nThank you for playing!")
        break