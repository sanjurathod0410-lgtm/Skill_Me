# Terminal Quiz from a Text File

A Python command-line quiz application that loads questions from a text file, checks user answers, and displays a final score summary.

## How to Run
1. Make sure Python 3 is installed on your computer.
2. Open your terminal in this folder and run:
   ```bash
   python3 quiz.py
   ```

## How to Add More Questions
Open `questions.txt` and add a new line using the format `question|answer`:
```text
What is the largest ocean on Earth?|Pacific Ocean
```
## Week 2: Decks, Classes & Saved Progress

Upgraded the Week 1 quiz into a modular, object-oriented Python application with multiple question decks, multiple-choice support, and persistent per-player stats stored in JSON.

### Features
- **Multiple decks (`decks.json`):** Organizes questions into decks (`Python Basics`, `DBMS`) supporting both typed answers and `A`/`B`/`C`/`D` multiple-choice options.
- **OOP design (`models.py`):** Implements `Question`, `Deck`, and `QuizSession` classes, keeping input/output out of `Question` and `Deck` so the logic stays clean and testable.
- **Persistent progress (`storage.py`):** Loads decks, auto-creates `progress.json` on the first run, and saves per-player attempts, best scores, ISO timestamps, and missed questions.
- **Main menu & CLI (`main.py`):** Prompts for the player's name and offers options to choose a deck, play, view personal stats, practise mistakes, or quit.
- **Practise mistakes mode:** Lets players re-attempt only the questions they got wrong in their previous round.

### Project Structure (Week 2 Files)
```text
terminal-quiz/
├── decks.json       # Question decks (typed + MCQ)
├── models.py        # Question, Deck, and QuizSession classes
├── storage.py       # JSON loading/saving and stats tracking
├── main.py          # Main menu and quiz loop
└── progress.json    # Auto-created local player stats (gitignored)
