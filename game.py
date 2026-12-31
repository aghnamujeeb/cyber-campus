budget = 1000

departments = {
    "Computer Lab": 60,
    "Library": 60,
    "Admin Office": 60,
    "Student Portal": 60,
}

# Incidents each upgrade protects against
training = ["phishing", "weak password", "data leak"]
firewall = ["malware", "suspicious login", "data leak"]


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


def phishing_incident():
    print("\nAn email in the Admin Office says: 'Your account will be locked. Send your password now.'")
    print("1. Send a warning email to staff (free)")
    print("2. Ignore the email (free)")
    print("3. Train staff and turn on the email filter (150 coins)")

    choice = input("Your choice: ")

    # Ask again if the choice is invalid or too expensive
    while choice not in ["1", "2", "3"] or (choice == "3" and budget < 150):
        choice = input("Choose an option you can use (1, 2 or 3): ")

    if choice == "1":
        average_response("Admin Office")
        print("A warning helps, but it does not stop the email.")
    elif choice == "2":
        poor_response("Admin Office", "phishing", [])
        print("Someone may share their password. Never ignore phishing.")
    else:
        best_response("Admin Office")
        print("Training and filtering stop the attack at its source.")


def play_game():
    global budget

    for round_number in range(1, 11):
        if round_number > 1:
            budget = budget + 100

        print("\nRound", round_number)
        show_status()
        phishing_incident()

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