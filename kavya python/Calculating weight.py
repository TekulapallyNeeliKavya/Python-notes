weight = int(input("Enter your weight:"))
if weight < 50:
    BMI = "underweight"
elif weight>50<80:
    BMI = "normalweight"
elif  weight >80:
    BMI = "overweight"
else:
    BMI = "NOT VALID"

print(f"Your weight is : {BMI}")
