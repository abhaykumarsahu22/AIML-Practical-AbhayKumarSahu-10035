# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 3 | Practical: 13

state = {
    "on": {"A": "B", "B": "C"},
    "on_table": {"C"},
    "clear": {"A"}
}

def is_valid(s):
    for top, bot in s["on"].items():
        if top == bot or top in s["on_table"]:
            return False
        if bot in s["clear"]:
            return False
    return True

print("Initial State:", state)
print("Valid state?", is_valid(state))

bad_state = {
    "on": {"A": "B"},
    "on_table": {"A", "B"},
    "clear": {"A", "B"}
}
print("Bad State valid?", is_valid(bad_state))