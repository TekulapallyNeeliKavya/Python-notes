score = int(input("Enter your marks:"))
if score > 90:
    Grade = "A"
elif score > 80:
    Grade = "B"
elif score > 70:
    Grade = "C"
elif score > 60:
    Grade = "D"
else :
    Grade = "FAIL"

print(f"\n {score} marks gets a grade {Grade}")
