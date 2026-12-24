# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 4 | Practical: 23

def winner(b):
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for i, j, k in wins:
        if b[i] == b[j] == b[k] != " ":
            return b[i]
    return None

def minmax(b, is_max):
    w = winner(b)
    if w == "X": return 1
    if w == "O": return -1
    if " " not in b: return 0
    best = -2 if is_max else 2
    for i in range(9):
        if b[i] == " ":
            b[i] = "X" if is_max else "O"
            v = minmax(b, not is_max)
            b[i] = " "
            best = max(best, v) if is_max else min(best, v)
    return best

b = ["X","O","X"," ","O"," "," "," "," "]
best_v, move = -2, -1
for i in range(9):
    if b[i] == " ":
        b[i] = "X"
        v = minmax(b, False)
        b[i] = " "
        if v > best_v:
            best_v, move = v, i
print(f"Best move for X: index {move} (score: {best_v})")