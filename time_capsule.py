from datetime import datetime, date
import json
import os

FILE_NAME = "capsules.json"
DATE_FORMAT = "%d-%m-%Y"


class Capsule:
    def __init__(self, title, message, unlock_date):
        self.title = title
        self.message = message
        self.unlock_date = unlock_date

    def status(self):
        return "Ready" if date.today() >= self.unlock_date else "Locked"

    def to_dictionary(self):
        return {
            "title": self.title,
            "message": self.message,
            "unlock_date": self.unlock_date.strftime(DATE_FORMAT)
        }


def save_capsules(capsules):
    data = [capsule.to_dictionary() for capsule in capsules]
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_capsules():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

        capsules = []
        for item in data:
            unlock_date = datetime.strptime(
                item["unlock_date"], DATE_FORMAT
            ).date()
            capsules.append(
                Capsule(item["title"], item["message"], unlock_date)
            )
        return capsules
    except (json.JSONDecodeError, KeyError, ValueError, TypeError) as error:
        print("Could not load capsule file:", error)
        return []


def find_capsule(capsules, title):
    for capsule in capsules:
        if capsule.title.lower() == title.lower():
            return capsule
    return None


def create_capsule(capsules):
    title = input("Enter title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return

    if find_capsule(capsules, title):
        print("A capsule with this title already exists.")
        return

    message = input("Enter message: ").strip()
    if not message:
        print("Message cannot be empty.")
        return

    date_text = input("Enter unlock date (DD-MM-YYYY): ").strip()
    try:
        unlock_date = datetime.strptime(date_text, DATE_FORMAT).date()
    except ValueError:
        print("Invalid date. Please use DD-MM-YYYY.")
        return

    if unlock_date < date.today():
        print("Past dates are not allowed.")
        return

    capsules.append(Capsule(title, message, unlock_date))
    save_capsules(capsules)
    print("Capsule sealed.")


def view_capsules(capsules):
    if not capsules:
        print("No capsules found.")
        return

    print("\\n--- ALL CAPSULES ---")
    for number, capsule in enumerate(capsules, start=1):
        print(f"{number}. {capsule.title}")
        print(f"   Unlock date: {capsule.unlock_date.strftime(DATE_FORMAT)}")
        print(f"   Status: {capsule.status()}")


def open_capsule(capsules):
    title = input("Enter title: ").strip()
    capsule = find_capsule(capsules, title)

    if capsule is None:
        print("Capsule not found.")
    elif date.today() >= capsule.unlock_date:
        print("\\n===== CAPSULE MESSAGE =====")
        print(capsule.message)
        print("===========================")
    else:
        remaining = (capsule.unlock_date - date.today()).days
        print(f"This capsule is locked. Come back in {remaining} days.")


def next_capsule(capsules):
    locked = [capsule for capsule in capsules
              if capsule.unlock_date > date.today()]

    if not locked:
        print("There are no locked capsules.")
        return

    next_one = min(locked, key=lambda item: item.unlock_date)
    days = (next_one.unlock_date - date.today()).days
    print("Next capsule to unlock:")
    print("Title:", next_one.title)
    print("Unlock date:", next_one.unlock_date.strftime(DATE_FORMAT))
    print("Days remaining:", days)


def main():
    capsules = load_capsules()
    print("Welcome to Time Capsule!")

    while True:
        print("\\n===== TIME CAPSULE =====")
        print("1. Create a capsule")
        print("2. View all capsules")
        print("3. Open a capsule")
        print("4. Next capsule to unlock")
        print("5. Exit")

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
            save_capsules(capsules)
            print("Capsules saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
