# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 5 | Practical: 27

att = float(input("Attendance (%): "))
marks = float(input("Internal marks (out of 50): "))

if att >= 75 and marks >= 20:
    res = "Pass"
elif att >= 60 and marks >= 15:
    res = "Borderline"
else:
    res = "At Risk / Fail"

print("Predicted Outcome:", res)