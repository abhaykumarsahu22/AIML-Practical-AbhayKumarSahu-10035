# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 4 | Practical: 21

def combine_cf(cf1, cf2):
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1 - cf1)
    if cf1 < 0 and cf2 < 0:
        return cf1 + cf2 * (1 + cf1)
    return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))

cf_fever = 0.6
cf_cough = 0.7
combined = combine_cf(cf_fever, cf_cough)
print(f"Combined CF for Flu: {combined:.3f} ({combined*100:.1f}%)")