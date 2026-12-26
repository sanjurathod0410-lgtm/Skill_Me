from dataclasses import dataclass, field
from datetime import datetime


LETTERS = ["A", "B", "C", "D"]


@dataclass
class Question:
    text: str
    answer: str
    choices: list[str] | None = None

    @property
    def is_mcq(self) -> bool:
        return bool(self.choices)

    def formatted_choices(self) -> list[str]:
        if not self.choices:
            return []
        return [f"{LETTERS[i]}) {choice}" for i, choice in enumerate(self.choices[:4])]

    def check(self, user_answer: str) -> bool:
        cleaned = user_answer.strip()
        if not cleaned:
            return False

        if self.is_mcq:
            expected = self.answer.strip().upper()
            # Accept either the letter ("B") or exact choice text
            if cleaned.upper() == expected:
                return True
            if self.choices and expected in LETTERS:
                idx = LETTERS.index(expected)
                if idx < len(self.choices):
                    return cleaned.lower() == self.choices[idx].strip().lower()
            return False

        return cleaned.lower() == self.answer.strip().lower()


@dataclass
class Deck:
    name: str
    questions: list[Question] = field(default_factory=list)

    @classmethod
    def from_dict(cls, name: str, raw_questions: list[dict]) -> "Deck":
        questions = [
            Question(
                text=item["text"],
                answer=item["answer"],
                choices=item.get("choices"),
            )
            for item in raw_questions
        ]
        return cls(name=name, questions=questions)


class QuizSession:
    def __init__(self, deck: Deck, questions: list[Question] | None = None):
        self.deck = deck
        self.questions = questions if questions is not None else deck.questions
        self.score = 0
        self.mistakes: list[dict] = []

    def record_answer(self, question: Question, user_answer: str) -> bool:
        is_correct = question.check(user_answer)
        if is_correct:
            self.score += 1
        else:
            self.mistakes.append(
                {
                    "text": question.text,
                    "answer": question.answer,
                    "choices": question.choices,
                    "user_answer": user_answer,
                }
            )
        return is_correct

    def finish(self) -> dict:
        return {
            "deck": self.deck.name,
            "score": self.score,
            "total": len(self.questions),
            "date": datetime.now().isoformat(),
            "mistakes": [
                {
                    "text": m["text"],
                    "answer": m["answer"],
                    "choices": m["choices"],
                }
                for m in self.mistakes
            ],
        }