num = int(input("Enter a numbner:"))
n = num
nod = len(str(n))
total = 0
while n >0:
    last_digit = n%10
    total = total + (last_digit**nod)
    n = n //10

if total == num:
    print(f"{num} is an armstrong number.")
else: 
    print(f"{num} is not an armstrong number.")

"""
time complexity:
O(log10(N))  # here n is number , not number of digits.


space complexity:
O(1
)"""