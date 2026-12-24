# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 3 | Practical: 18

s = input("Enter symptoms (comma-separated, e.g. no_start,dim_lights,overheating,squeak): ").lower().split(",")
s = {x.strip() for x in s}

if "no_start" in s and "dim_lights" in s:
    print("Diagnosis: Dead or weak battery.")
elif "no_start" in s:
    print("Diagnosis: Check fuel tank or starter motor.")
elif "overheating" in s:
    print("Diagnosis: Low coolant or faulty radiator fan.")
elif "squeak" in s:
    print("Diagnosis: Worn brake pads or loose belt.")
else:
    print("Diagnosis: General service check recommended.")