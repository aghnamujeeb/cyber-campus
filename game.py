import random
from upgrades import owned, buy_upgrade
from incidents import incidents

budget = 1000

departments = {
    "Computer Lab": 60,
    "Library": 60,
    "Admin Office": 60,
    "Student Portal": 60,
}


def show_status():
    print("Budget:", budget)
    for name, score in departments.items():
        print(name, "score:", score)


def best_response(department):
    global budget

    budget = budget - 150
    departments[department] = min(100, departments[department] + 12)
    print(department, "score now:", departments[department])
    print("Budget:", budget)


def average_response(department):
    departments[department] = min(100, departments[department] + 4)
    print(department, "score now:", departments[department])


def poor_response(department, incident, upgrades):
    damage = 15

    # A matching upgrade reduces the damage
    for upgrade in upgrades:
        if incident in upgrade:
            damage = 8

    departments[department] = departments[department] - damage
    print(department, "score now:", departments[department])


def ask_choice(options):
    while True:
        choice = input("Your choice: ")

        if choice in ["1", "2", "3"]:
            kind, text, lesson = options[int(choice) - 1]
            if kind != "best" or budget >= 150:
                return kind, lesson

        print("Choose an option you can use (1, 2 or 3).")


def run_incident(incident):
    department = incident["department"]
    options = incident["options"].copy()
    random.shuffle(options)

    print("\n" + department + ": " + incident["story"])
    for number, option in enumerate(options, 1):
        print(str(number) + ".", option[1])

    kind, lesson = ask_choice(options)

    if kind == "best":
        best_response(department)
    elif kind == "average":
        average_response(department)
    else:
        poor_response(department, incident["type"], owned[department])

    print(lesson)


def play_game():
    global budget

    # Each incident appears twice in 10 rounds
    order = incidents * 2
    random.shuffle(order)

    for round_number in range(1, 11):
        if round_number > 1:
            budget = budget + 100

        print("\nRound", round_number)
        show_status()
        budget = budget - buy_upgrade(budget)
        run_incident(order[round_number - 1])

        if min(departments.values()) < 20:
            print("Game over: a department fell below 20.")
            return

    average = sum(departments.values()) / len(departments)
    print("Campus score:", average)

    if average >= 80:
        print("You win!")
    else:
        print("You lose.")


play_game()