from gtts import gTTS
import os

QUESTION_FILE = "questions.txt"
RESULT_FILE = "quiz_result.txt"


# ------------------ Function to Add Questions ------------------
def add_question():
    q = input("Enter Question: ")
    opt1 = input("Option 1: ")
    opt2 = input("Option 2: ")
    opt3 = input("Option 3: ")
    opt4 = input("Option 4: ")
    ans = input("Correct Option Number (1-4): ")

    with open(QUESTION_FILE, "a") as f:
        f.write(f"{q};{opt1},{opt2},{opt3},{opt4};{ans}\n")

    print("\n✔ Question Saved Successfully!\n")


# ------------------ Load Questions From File ------------------
def load_questions():
    questions = []
    if not os.path.exists(QUESTION_FILE):
        print("No question file found. Add questions first.")
        return questions

    with open(QUESTION_FILE, "r", encoding="utf-8") as f:
        for line in f:
            q, options, ans = line.strip().split(";")
            options = options.split(",")
            questions.append((q, options, ans))
    return questions


# ------------------ Start Quiz ------------------
def start_quiz():
    questions = load_questions()
    if not questions:
        return

    score = 0
    wrong_answers = []

    for q, options, ans in questions:
        print("\n" + q)
        for i, opt in enumerate(options, 1):
            print(f"{i}. {opt}")

        user = input("Your Answer (1-4): ")

        if user == ans:
            print("✔ Correct!")
            score += 1
        else:
            print("✘ Wrong!")
            wrong_answers.append((q, options, ans, user))

    # Print & save result
    print(f"\nQuiz Completed! Score: {score}/{len(questions)}")

    with open(RESULT_FILE, "w", encoding="utf-8") as f:
        f.write(f"Score: {score}/{len(questions)}\n\nWrong Answers:\n")

        for q, options, ans, user in wrong_answers:
            f.write(f"\nQuestion: {q}\nCorrect Answer: {ans}\nYour Answer: {user}\n")

    print(f"\n✔ Result saved to '{RESULT_FILE}'")

    # Convert result to speech using gTTS
    result_text = f"You scored {score} out of {len(questions)} in the quiz."
    speech = gTTS(text=result_text, lang='en')
    speech.save("result.mp3")
    os.system("start result.mp3")
    print("🔊 Voice result saved as result.mp3 and played.")


# ------------------ Main Menu ------------------
while True:
    print("\n===== QUIZ SYSTEM =====")
    print("1. Add Question")
    print("2. Start Quiz")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_question()
    elif choice == "2":
        start_quiz()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
