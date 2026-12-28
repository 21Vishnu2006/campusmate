from pathlib import Path

rules_path = Path(__file__).parent / "college_rules.txt"

with open(rules_path, "r", encoding="utf-8") as file:
    rules = file.read()

print("CampusMate College Rules")
print("------------------------")
print(rules)