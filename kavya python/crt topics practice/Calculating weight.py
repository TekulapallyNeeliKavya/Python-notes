weight = int(input("Enter your weight:"))
bmi = weight
if bmi < 50:
    category = "underweight"
elif 50 <= bmi < 80 :
    category = "normalweight"
else:
    category = "overweight"

print(f"Your bmi is : {bmi}")
print(f"You are categorized as : {category}")
