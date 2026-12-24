# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 5 | Practical: 25

data = [
    ("sunny", "no"), ("sunny", "no"), ("rainy", "yes"),
    ("rainy", "yes"), ("overcast", "yes"), ("sunny", "yes")
]

n = len(data)
p_yes = sum(1 for _, c in data if c == "yes") / n
p_no = 1 - p_yes

def cond(val, cls):
    sub = [x for x, c in data if c == cls]
    return sum(1 for x in sub if x == val) / len(sub)

w = input("Weather (sunny/rainy/overcast): ").strip().lower()
py = p_yes * cond(w, "yes")
pn = p_no * cond(w, "no")
print(f"P(Yes)={py:.3f} | P(No)={pn:.3f} -> Play: {'Yes' if py >= pn else 'No'}")