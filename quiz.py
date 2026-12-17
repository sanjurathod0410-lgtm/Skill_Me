def load_questions(path):
    questions = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if "|" in line:
                question_text, answer_text = line.split("|", 1)
                questions.append({
                    "question": question_text.strip(),
                    "answer": answer_text.strip()
                })
    return questions


def ask_question(q):
    user_answer = input(f"\n{q['question']}\nYour answer: ")
    return user_answer.strip().lower() == q["answer"].strip().lower()


def run_quiz(questions):
    score = 0
    wrong_answers = []

    for index, q in enumerate(questions, start=1):
        print(f"\n--- Question {index} of {len(questions)} ---")
        is_correct = ask_question(q)

        if is_correct:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer was: {q['answer']}")
            wrong_answers.append(q)

    return score, wrong_answers


def show_summary(score, total, wrong_answers):
    percentage = (score / total) * 100 if total > 0 else 0
    print("\n" + "=" * 35)
    print("           QUIZ SUMMARY")
    print("=" * 35)
    print(f"Score:      {score} / {total}")
    print(f"Percentage: {percentage:.1f}%")

    if wrong_answers:
        print("\nQuestions you missed:")
        for item in wrong_answers:
            print(f"- {item['question']} (Correct answer: {item['answer']})")
    else:
        print("\nPerfect score! You got every question right.")


if __name__ == "__main__":
    quiz_questions = load_questions("questions.txt")
    final_score, missed = run_quiz(quiz_questions)
    show_summary(final_score, len(quiz_questions), missed)
