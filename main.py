from datetime import datetime, date
from pathlib import Path
import json

from capsule_utils import load_capsules, save_capsules, find_capsule, get_capsule_status

DATA_FILE = Path("data/capsules.json")


class Capsule:
    def __init__(self, title, message, unlock_date):
        self.title = title
        self.message = message
        self.unlock_date = unlock_date

    def to_dictionary(self):
        return {
            "title": self.title,
            "message": self.message,
            "unlock_date": self.unlock_date.strftime("%d-%m-%Y")
        }


def create_capsule(capsules):
    print("\n--- Create a Capsule ---")
    title = input("Enter title: ").strip()

    if not title:
        print("Title cannot be empty.")
        return

    if find_capsule(capsules, title) is not None:
        print("A capsule with this title already exists.")
        return

    message = input("Enter message: ").strip()
    if not message:
        print("Message cannot be empty.")
        return

    date_text = input("Enter unlock date (DD-MM-YYYY): ").strip()
    try:
        unlock_date = datetime.strptime(date_text, "%d-%m-%Y").date()
    except ValueError:
        print("Invalid date. Please use DD-MM-YYYY.")
        return

    if unlock_date < date.today():
        print("Past dates are not allowed.")
        return

    capsule = Capsule(title, message, unlock_date)
    capsules.append(capsule)
    save_capsules(capsules, DATA_FILE)
    print("Capsule sealed.")


def view_capsules(capsules):
    print("\n--- All Capsules ---")
    if not capsules:
        print("No capsules found.")
        return

    for number, capsule in enumerate(capsules, start=1):
        status, _ = get_capsule_status(capsule)
        print(f"{number}. {capsule.title} | Unlock date: "
              f"{capsule.unlock_date.strftime('%d-%m-%Y')} | {status}")


def open_capsule(capsules):
    print("\n--- Open a Capsule ---")
    title = input("Enter title: ").strip()
    capsule = find_capsule(capsules, title)

    if capsule is None:
        print("Capsule not found.")
        return

    status, days_left = get_capsule_status(capsule)
    if status == "Ready":
        print("\nYour message:")
        print(capsule.message)
    else:
        print(f"This capsule is locked. Come back in {days_left} days.")


def next_capsule(capsules):
    print("\n--- Next Capsule to Unlock ---")
    locked = [capsule for capsule in capsules
              if get_capsule_status(capsule)[0] == "Locked"]

    if not locked:
        print("There are no locked capsules.")
        return

    upcoming = min(locked, key=lambda item: item.unlock_date)
    days_left = (upcoming.unlock_date - date.today()).days
    print(f"Next capsule: {upcoming.title}")
    print(f"Unlock date: {upcoming.unlock_date.strftime('%d-%m-%Y')}")
    print(f"Days remaining: {days_left}")


def display_menu():
    print("\n===== TIME CAPSULE =====")
    print("1. Create a capsule")
    print("2. View all capsules")
    print("3. Open a capsule")
    print("4. Next capsule to unlock")
    print("5. Exit")


def main():
    capsules = load_capsules(DATA_FILE)
    print("Welcome to Time Capsule – Letters to Your Future Self!")

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            create_capsule(capsules)
        elif choice == "2":
            view_capsules(capsules)
        elif choice == "3":
            open_capsule(capsules)
        elif choice == "4":
            next_capsule(capsules)
        elif choice == "5":
            save_capsules(capsules, DATA_FILE)
            print("Your capsules are saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
