# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 4 | Practical: 20

p_b = 0.001
p_e = 0.002
p_a = {
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001
}

def joint(b, e, a):
    pb = p_b if b else 1 - p_b
    pe = p_e if e else 1 - p_e
    pa = p_a[(b, e)] if a else 1 - p_a[(b, e)]
    return pb * pe * pa

print("P(B=T, E=F, A=T):", round(joint(True, False, True), 6))
p_alarm = sum(joint(b, e, True) for b in (True, False) for e in (True, False))
p_b_given_a = sum(joint(True, e, True) for e in (True, False)) / p_alarm
print("P(Alarm=T):", round(p_alarm, 6))
print("P(Burglary=T | Alarm=T):", round(p_b_given_a, 4))