num = int(input("Enter a number:"))
count = 0
while num >0 :
    num = num//10
    count+=1
print(count)

"""
time complexity :
O(log10(n)) because we are dividing with 10.
if we divide with 5 the TC is O(log5(n))

space complexity :
O(1) because we a taking only 2 variables
"""



