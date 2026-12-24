# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 5 | Practical: 28

scores = [20, 35, 45, 50, 55, 65, 80, 90]
labels = [0, 0, 0, 0, 1, 1, 1, 1]

for t in [30, 50, 75]:
    preds = [1 if s >= t else 0 for s in scores]
    acc = sum(p == y for p, y in zip(preds, labels)) / len(labels)
    print(f"Threshold {t}: Preds={preds} | Accuracy={acc*100:.1f}%")