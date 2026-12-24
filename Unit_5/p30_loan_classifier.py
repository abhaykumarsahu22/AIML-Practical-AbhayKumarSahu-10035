# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 5 | Practical: 30

# (income_k, credit_score, actual_approved)
data = [
    (60, 720, 1), (30, 580, 0), (80, 750, 1),
    (25, 620, 0), (50, 690, 1), (40, 600, 0)
]

preds = [1 if inc >= 45 and cs >= 650 else 0 for inc, cs, _ in data]
actual = [a for _, _, a in data]

tp = sum(a == 1 and p == 1 for a, p in zip(actual, preds))
fp = sum(a == 0 and p == 1 for a, p in zip(actual, preds))
fn = sum(a == 1 and p == 0 for a, p in zip(actual, preds))

prec = tp / (tp + fp) if (tp + fp) else 0
rec = tp / (tp + fn) if (tp + fn) else 0
f1 = 2 * prec * rec / (prec + rec) if (prec + rec) else 0

print(f"Precision={prec:.2f}, Recall={rec:.2f}, F1-Score={f1:.2f}")