#Continue.
for number in range(1,6):
    if number == 3:
        print("Skipping number 3")
        continue
    print("Number:", number)

#Example2:Skipping negative numbers
num = [2,-5,9,3,-4,6]
for number in num:
    if number <0 :
        print(f"\nSkipping negative number: {number}")
        continue
    print(f"\n{number}")

#Example 3:Skip multiple of 3.
for num in range(1,30):
    if num%3 == 0:
        continue
    print(num)
