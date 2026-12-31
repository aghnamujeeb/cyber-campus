budget = 1000
departments = {
    "Computer Lab": 60,
    "Library": 60,
    "Admin Office": 60,
    "Student Portal": 60,
}
print("Budget:", budget)
for name, score in departments.items():
    print(name, score)
    
# Player ne phishing email ignore kar di
departments["Admin Office"] = departments["Admin Office"] - 15
print("Admin Office Now:", departments["Admin Office"])