from datetime import datetime, date
import json
from pathlib import Path


def save_capsules(capsules, file_path):
    """Save capsule objects as a list of dictionaries in a JSON file."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    data = [capsule.to_dictionary() for capsule in capsules]
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def load_capsules(file_path):
    """Load saved capsules. A missing file is treated as a new collection."""
    path = Path(file_path)

    if not path.exists():
        return []

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        capsules = []
        for item in data:
            unlock_date = datetime.strptime(
                item["unlock_date"], "%d-%m-%Y"
            ).date()

            from main import Capsule
            capsules.append(
                Capsule(item["title"], item["message"], unlock_date)
            )
        return capsules

    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        print(f"Could not read the saved capsule file: {error}")
        return []


def find_capsule(capsules, title):
    """Find a capsule by title without revealing its message."""
    for capsule in capsules:
        if capsule.title.casefold() == title.casefold():
            return capsule
    return None


def get_capsule_status(capsule):
    """Return status and days remaining based on today's date."""
    remaining = (capsule.unlock_date - date.today()).days

    if remaining <= 0:
        return "Ready", 0
    return "Locked", remaining
