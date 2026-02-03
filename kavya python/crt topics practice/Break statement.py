#Break statement.
#Example 1:
for number in range (1,10):
    if number == 5:
        print("Breaking the loop at number 5 ")
        break
    print("Number:",number)

#Example 2:
for num in range(1,100):
    if num%13 == 0 :
        print(f"\nFound it ! The first number divisible by 13 is {num}")
        break

#Example 3:First even number.
for num in range (1,10):
    if num % 2 == 0:
        print(f"\nThe first even number is {num}")
        break

numbers = [1,3,7,10,5,8]
for num in numbers :
    if num % 2 == 0 :
        print(f"\nThe first even number is {num}")
        break
    print(num)
else:
    print(f"\nNo even number found.")

#Example 4:exiting loop.
while True:
    user_input = input("Enter 'exit' to stop:")
    if user_input == 'exit':
        print("Exiting loop...")
        break
    print("You entered:", user_input)


































