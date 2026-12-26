import json
from pathlib import Path
from models import Deck


def load_decks(filepath: str = "decks.json") -> dict[str, Deck]:
    path = Path(filepath)
    with path.open("r", encoding="utf-8") as f:
        raw_data = json.load(f)

    return {
        deck_name: Deck.from_dict(deck_name, questions)
        for deck_name, questions in raw_data.items()
    }


def load_progress(filepath: str = "progress.json") -> dict:
    path = Path(filepath)
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except FileNotFoundError:
        save_progress({}, filepath)
        return {}
    except json.JSONDecodeError:
        return {}


def save_progress(progress: dict, filepath: str = "progress.json") -> None:
    path = Path(filepath)
    with path.open("w", encoding="utf-8") as f:
        json.dump(progress, f, indent=2)


def record_session_result(progress: dict, player_name: str, result: dict) -> dict:
    player_key = player_name.strip()
    player_data = progress.setdefault(
        player_key,
        {
            "history": [],
            "decks": {},
        },
    )

    player_data["history"].append(result)

    deck_name = result["deck"]
    deck_stats = player_data["decks"].setdefault(
        deck_name,
        {
            "attempts": 0,
            "best_score": 0,
            "last_total": result["total"],
            "last_mistakes": [],
        },
    )

    deck_stats["attempts"] += 1
    deck_stats["best_score"] = max(deck_stats["best_score"], result["score"])
    deck_stats["last_total"] = result["total"]
    deck_stats["last_mistakes"] = result.get("mistakes", [])

    return progress