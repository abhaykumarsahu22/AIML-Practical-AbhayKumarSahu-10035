# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 4 | Practical: 24

nodes = 0

def ab(d, i, is_max, vals, a, b):
    global nodes
    nodes += 1
    if d == 3:
        return vals[i]
    if is_max:
        best = -999
        for k in range(2):
            best = max(best, ab(d+1, i*2+k, False, vals, a, b))
            a = max(a, best)
            if b <= a:
                break
        return best
    best = 999
    for k in range(2):
        best = min(best, ab(d+1, i*2+k, True, vals, a, b))
        b = min(b, best)
        if b <= a:
            break
    return best

vals = [3, 5, 6, 9, 1, 2, 0, -1]
ans = ab(0, 0, True, vals, -999, 999)
print(f"Optimal Value: {ans} | Nodes Visited: {nodes}")