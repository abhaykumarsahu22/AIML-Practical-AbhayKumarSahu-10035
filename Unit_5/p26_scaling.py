# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 5 | Practical: 26

import numpy as np

x = np.array([10, 20, 30, 40, 50], dtype=float)
mm = (x - x.min()) / (x.max() - x.min())
std = (x - x.mean()) / x.std()

print("Original:", x)
print("Min-Max:", np.round(mm, 3))
print("Standardized:", np.round(std, 3))