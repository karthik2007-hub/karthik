import random

questions = [
    {
        "question": "What is the correct extension for a Python file?",
        "options": [".py", ".python", ".p", ".pt"],
        "answer": ".py"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["function", "def", "fun", "define"],
        "answer": "def"
    },
    {
        "question": "Which data type is used to store True or False?",
        "options": ["String", "Integer", "Boolean", "Float"],
        "answer": "Boolean"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "/*", "#", "--"],
        "answer": "#"
    },
    {
        "question": "Which function is used to display output in Python?",
        "options": ["display()", "show()", "print()", "output()"],
        "answer": "print()"
    },
    {
        "question": "Which collection is ordered and changeable?",
        "options": ["Tuple", "List", "Set", "FrozenSet"],
        "answer": "List"
    },
    {
        "question": "What is the result of 5 + 3 * 2?",
        "options": ["16", "11", "13", "10"],
        "answer": "11"
    },
    {
        "question": "Which keyword is used to create a loop over a sequence?",
        "options": ["loop", "repeat", "for", "iterate"],
        "answer": "for"
    },
    {
        "question": "Which function returns the length of a list?",
        "options": ["size()", "length()", "count()", "len()"],
        "answer": "len()"
    },
    {
        "question": "Which keyword is used to import a module?",
        "options": ["include", "import", "using", "module"],
        "answer": "import"
    }
]


def ask_question(question_number, question_data):
    print("\n" + "=" * 50)
    print(f"Question {question_number}")
    print(question_data["question"])
    print("=" * 50)

    options = question_data["options"]

    for index, option in enumerate(options, start=1):
        print(f"{index}. {option}")

    while True:
        try:
            choice = int(input("Enter your answer (1-4): "))

            if 1 <= choice <= 4:
                selected_answer = options[choice - 1]
                break
            else:
                print("Please enter a number between 1 and 4.")

        except ValueError:
            print("Please enter a valid number.")

    if selected_answer == question_data["answer"]:
        print("✓ Correct!")
        return True
    else:
        print(f"✗ Wrong! Correct answer: {question_data['answer']}")
        return False


def run_quiz():
    quiz_questions = questions.copy()
    random.shuffle(quiz_questions)

    score = 0

    print("\n" + "*" * 50)
    print("        PYTHON QUIZ APPLICATION")
    print("*" * 50)

    name = input("\nEnter your name: ")

    print(f"\nWelcome, {name}!")
    print("Answer the following 10 questions.")

    for number, question in enumerate(quiz_questions, start=1):
        if ask_question(number, question):
            score += 1

    total = len(quiz_questions)
    percentage = (score / total) * 100

    print("\n" + "=" * 50)
    print("                 QUIZ RESULT")
    print("=" * 50)

    print(f"Name       : {name}")
    print(f"Score      : {score}/{total}")
    print(f"Percentage : {percentage:.1f}%")

    if percentage >= 80:
        print("Result     : Excellent!")
    elif percentage >= 60:
        print("Result     : Good job!")
    elif percentage >= 40:
        print("Result     : Keep practicing!")
    else:
        print("Result     : Don't give up!")

    print("=" * 50)


while True:
    run_quiz()

    again = input("\nDo you want to play again? (y/n): ").lower()

    if again != "y":
        print("\nThanks for playing!")
        break