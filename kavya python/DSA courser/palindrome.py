num = int(input("Enter a number:"))
n = num
result = 0
while n > 0:
    last_digit = n % 10
    result = (result * 10) + last_digit
    n =  n//10
if result == num :
    print(f"{num} is a palindrome number")
else :
    print(f"{num} is not a palindrone number")

"""
time complexity:
O(log10(N)) because the number of iterations is based on number of times divided by 10


space comlxity :
O(1) because we are taking only 2 variables

"""