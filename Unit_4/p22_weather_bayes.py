# Name: Abhay Kumar Sahu | ERP: RU-25-10035 | Unit: 4 | Practical: 22

p_rain = 0.3
p_hum_given_rain = {"high": 0.8, "low": 0.2}
p_hum_given_no_rain = {"high": 0.3, "low": 0.7}

h = input("Humidity (high/low): ").strip().lower()
num = p_rain * p_hum_given_rain.get(h, 0.5)
den = num + (1 - p_rain) * p_hum_given_no_rain.get(h, 0.5)
print(f"P(Rain | Humidity={h}): {num/den:.3f} ({num/den*100:.1f}%)")