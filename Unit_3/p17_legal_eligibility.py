# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 3 | Practical: 17

age = int(input("Age: "))
cit = input("Citizen? (y/n): ").strip().lower() == "y"

print("Voting:", "Eligible" if age >= 18 and cit else "Not Eligible")
print("Driving (LMV):", "Eligible" if age >= 18 else "Not Eligible")
print("Employment:", "Eligible" if age >= 18 else "Not Eligible")