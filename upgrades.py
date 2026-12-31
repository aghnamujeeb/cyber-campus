training = ["phishing", "weak password", "data leak"]
firewall = ["malware", "suspicious login", "data leak"]

# Upgrades owned by each department
owned = {
    "Computer Lab": [],
    "Library": [],
    "Admin Office": [],
    "Student Portal": [],
}


def buy_upgrade(budget):
    print("\nUpgrades:")
    print("1. Training, 150 coins (phishing, weak password, data leak)")
    print("2. Firewall, 300 coins (malware, suspicious login, data leak)")
    choice = input("Choose 1 or 2, or press Enter to skip: ")

    if choice == "1":
        upgrade, cost = training, 150
    elif choice == "2":
        upgrade, cost = firewall, 300
    else:
        return 0

    if budget < cost:
        print("Not enough budget.")
        return 0

    names = list(owned)
    for number, name in enumerate(names, 1):
        print(str(number) + ".", name)

    pick = input("Department number: ")
    if pick not in ["1", "2", "3", "4"]:
        print("Skipped.")
        return 0

    name = names[int(pick) - 1]
    if upgrade in owned[name]:
        print("This department already has it.")
        return 0

    owned[name].append(upgrade)
    print("Upgrade added to", name)
    return cost