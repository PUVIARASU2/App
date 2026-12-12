"""Simple command-line to-do app. Tasks are saved in tasks.json."""
import json
import os

FILE = "tasks.json"


def load():
    if os.path.exists(FILE):
        with open(FILE) as f:
            return json.load(f)
    return []


def save(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def show(tasks):
    if not tasks:
        print("No tasks yet.")
    for i, t in enumerate(tasks, 1):
        mark = "x" if t["done"] else " "
        print(f"{i}. [{mark}] {t['title']}")


def main():
    tasks = load()
    while True:
        print("\n1) List  2) Add  3) Complete  4) Delete  5) Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            show(tasks)
        elif choice == "2":
            title = input("Task: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                save(tasks)
        elif choice == "3":
            show(tasks)
            n = input("Number to complete: ").strip()
            if n.isdigit() and 1 <= int(n) <= len(tasks):
                tasks[int(n) - 1]["done"] = True
                save(tasks)
        elif choice == "4":
            show(tasks)
            n = input("Number to delete: ").strip()
            if n.isdigit() and 1 <= int(n) <= len(tasks):
                tasks.pop(int(n) - 1)
                save(tasks)
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
