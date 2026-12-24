# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 5 | Practical: 29

y_true = [1, 1, 0, 1, 0, 0, 1, 0, 1, 0]
y_pred = [1, 0, 0, 1, 0, 1, 1, 0, 1, 0]

tp = sum(t == 1 and p == 1 for t, p in zip(y_true, y_pred))
tn = sum(t == 0 and p == 0 for t, p in zip(y_true, y_pred))
fp = sum(t == 0 and p == 1 for t, p in zip(y_true, y_pred))
fn = sum(t == 1 and p == 0 for t, p in zip(y_true, y_pred))
acc = (tp + tn) / len(y_true) * 100

print(f"TP={tp}, TN={tn}, FP={fp}, FN={fn}")
print(f"Accuracy: {acc:.2f}%")