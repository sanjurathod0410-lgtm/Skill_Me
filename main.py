from models import Deck, Question, QuizSession
from storage import (
    load_decks,
    load_progress,
    record_session_result,
    save_progress,
)


def choose_deck(decks: dict[str, Deck], current_deck: Deck | None) -> Deck:
    names = list(decks.keys())
    print("\nAvailable decks:")
    for i, name in enumerate(names, start=1):
        marker = " (selected)" if current_deck and current_deck.name == name else ""
        print(f"  {i}. {name} ({len(decks[name].questions)} questions){marker}")

    while True:
        choice = input("Pick a deck number: ").strip()
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(names):
                return decks[names[idx]]
        print("Invalid selection. Try again.")


def run_questions(deck: Deck, questions: list[Question], player_name: str, progress: dict) -> None:
    if not questions:
        print("No questions to run.")
        return

    session = QuizSession(deck=deck, questions=questions)
    print(f"\n--- {deck.name} ({len(questions)} questions) ---")

    for i, q in enumerate(questions, start=1):
        print(f"\nQ{i}: {q.text}")
        if q.is_mcq:
            for line in q.formatted_choices():
                print(f"  {line}")
            ans = input("Your answer (A/B/C/D): ").strip()
        else:
            ans = input("Your answer: ").strip()

        if session.record_answer(q, ans):
            print("Correct!")
        else:
            print(f"Not quite. Expected: {q.answer}")

    result = session.finish()
    record_session_result(progress, player_name, result)
    save_progress(progress)

    print(f"\nFinished! Score: {result['score']}/{result['total']} (saved to progress.json)")


def show_stats(progress: dict, player_name: str) -> None:
    player_data = progress.get(player_name.strip())
    print(f"\n=== Stats for {player_name} ===")
    if not player_data or not player_data.get("decks"):
        print("No games played yet.")
        return

    for deck_name, stats in player_data["decks"].items():
        print(
            f"- {deck_name}: {stats['attempts']} attempt(s) | "
            f"Best: {stats['best_score']}/{stats['last_total']}"
        )


def practice_mistakes(progress: dict, player_name: str, decks: dict[str, Deck]) -> None:
    player_data = progress.get(player_name.strip(), {})
    decks_stats = player_data.get("decks", {})

    mistake_decks = [
        (name, info["last_mistakes"])
        for name, info in decks_stats.items()
        if info.get("last_mistakes")
    ]

    if not mistake_decks:
        print("\nNo saved mistakes to practise right now!")
        return

    print("\nDecks with mistakes from your last run:")
    for i, (name, items) in enumerate(mistake_decks, start=1):
        print(f"  {i}. {name} ({len(items)} question(s))")

    choice = input("Pick a deck number (or Enter to cancel): ").strip()
    if not choice.isdigit():
        return

    idx = int(choice) - 1
    if not (0 <= idx < len(mistake_decks)):
        print("Invalid selection.")
        return

    deck_name, raw_mistakes = mistake_decks[idx]
    deck = decks.get(deck_name, Deck(name=deck_name))
    questions = [
        Question(
            text=m["text"],
            answer=m["answer"],
            choices=m.get("choices"),
        )
        for m in raw_mistakes
    ]
    run_questions(deck, questions, player_name, progress)


def main() -> None:
    decks = load_decks("decks.json")
    progress = load_progress("progress.json")

    player_name = ""
    while not player_name:
        player_name = input("Enter your name: ").strip()

    current_deck: Deck | None = next(iter(decks.values()), None)

    while True:
        active_name = current_deck.name if current_deck else "None"
        print(f"\n=== Main Menu (Player: {player_name} | Deck: {active_name}) ===")
        print("1. Choose deck")
        print("2. Play")
        print("3. View my stats")
        print("4. Practise mistakes (stretch)")
        print("5. Quit")

        choice = input("Select an option: ").strip()
        if choice == "1":
            current_deck = choose_deck(decks, current_deck)
        elif choice == "2":
            if current_deck is None:
                current_deck = choose_deck(decks, None)
            run_questions(current_deck, current_deck.questions, player_name, progress)
        elif choice == "3":
            show_stats(progress, player_name)
        elif choice == "4":
            practice_mistakes(progress, player_name, decks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1–5.")


if __name__ == "__main__":
    main()