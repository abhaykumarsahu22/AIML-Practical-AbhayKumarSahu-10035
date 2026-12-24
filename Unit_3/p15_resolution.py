# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 3 | Practical: 15

def unify(x, y, s={}):
    if x == y:
        return s
    if isinstance(x, str) and x.islower():
        return {**s, x: y}
    if isinstance(y, str) and y.islower():
        return {**s, y: x}
    return None

def resolve(c1, c2):
    r = []
    for a in c1:
        for b in c2:
            if a == "~" + b or b == "~" + a:
                r.append(list((set(c1) - {a}) | (set(c2) - {b})))
    return r

print("Unify(x, John):", unify("x", "John"))
clauses = [["~P", "Q"], ["P"], ["~Q"]]
res1 = resolve(clauses[0], clauses[1])
print("Step 1 (resolve ~P|Q and P):", res1)
res2 = resolve(res1[0], clauses[2])
print("Step 2 (resolve Q and ~Q):", res2)
print("Theorem proved!" if [] in res2 else "Not proved.")