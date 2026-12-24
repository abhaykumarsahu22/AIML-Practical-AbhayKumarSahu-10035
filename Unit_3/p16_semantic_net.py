# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 3 | Practical: 16

facts = {("Tweety", "is_a", "Canary")}
rules = [
    ("is_a", "Canary", "is_a", "Bird"),
    ("is_a", "Bird", "can", "Fly"),
    ("is_a", "Bird", "has", "Feathers")
]

changed = True
while changed:
    changed = False
    new_facts = set()
    for (x, r1, y) in facts:
        for (rr1, yy, r2, z) in rules:
            if r1 == rr1 and y == yy and (x, r2, z) not in facts:
                new_facts.add((x, r2, z))
                changed = True
    facts |= new_facts

print("Inferred Knowledge:")
for f in sorted(facts):
    print(f)