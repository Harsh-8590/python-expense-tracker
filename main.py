FILE_NAME = "expenses.txt"


def add():
    date = input("Enter date (yyyy-mm-dd): ").strip()
    category = input("Enter where you spent: ").strip().replace(",", " ").title()

    while True:
        try:
            cost = float(input("Enter how much you spent: "))
            if cost > 0:
                break
            print("Amount must be more than 0.")
        except ValueError:
            print("Please enter a number.")

    description = input("Enter description: ").strip().replace(",", " ")

    with open(FILE_NAME, "a") as f:
        f.write(f"{date},{category},{cost},{description}\n")

    print("Expense added!")


def view():
    try:
        with open(FILE_NAME, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        lines = []

    if not lines:
        print("No expenses yet.")
        return

    for number, line in enumerate(lines, start=1):
        print(number, line.strip())


if __name__ == "__main__":
    while True:
        menu = input("\n1. Add\n2. View\n3. Exit\nEnter choice: ").strip()

        if menu == "1":
            add()
        elif menu == "2":
            view()
        elif menu == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2 or 3.")