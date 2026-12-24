# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 3 | Practical: 14

courses = {
    "ai": ["Machine Learning", "Neural Networks", "NLP"],
    "web": ["React & Frontend", "Backend APIs", "Full Stack"],
    "security": ["Ethical Hacking", "Cryptography", "Network Security"],
    "data": ["Data Science", "Big Data", "Power BI"]
}

interest = input("Enter interest (ai/web/security/data): ").strip().lower()
recs = courses.get(interest, ["Python Basics", "Cloud Computing"])
print("Recommended Electives:", ", ".join(recs))