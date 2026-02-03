#Continue.
#Example1 : print all numbers from 1 to 10 , but skip 5.
for i in range (1,11):
    if i == 5 :
        continue   #skip this iteration 
    print(i)

#Example 2 : 
for number in range(1,6):
    if number == 3:
        print("Skipping number 3")
        continue
    print("Number:", number)

#Example3 : Skipping negative numbers
num = [2,-5,9,3,-4,6]
for number in num:
    if number <0 :
        print(f"\nSkipping negative number: {number}")
        continue
    print(f"\n{number}")

#Example 4 : Skip multiple of 3.
for num in range(1,30):
    if num%3 == 0:
        continue
    print(num)
