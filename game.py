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


def poor_response(department, incident, upgrades):
    damage = 15

    # A matching upgrade reduces the damage
    for upgrade in upgrades:
        if incident in upgrade:
            damage = 8

    departments[department] = departments[department] - damage
    print(department, "score now:", departments[department])


show_status()

# Test: training blocks part of phishing, firewall does not
poor_response("Admin Office", "phishing", [training])
poor_response("Library", "phishing", [firewall])