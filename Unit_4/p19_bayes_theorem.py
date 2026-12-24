# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 4 | Practical: 19

p_d = 0.01
p_pos_d = 0.99
p_pos_nd = 0.05

p_pos = p_pos_d * p_d + p_pos_nd * (1 - p_d)
p_d_pos = (p_pos_d * p_d) / p_pos

print(f"P(Positive): {p_pos:.4f}")
print(f"P(Disease | Positive): {p_d_pos:.4f} ({p_d_pos*100:.2f}%)")