#W8)1)
#using loop
def sum_natural_number(N):
    total = 0
    count = 1
    while count <= N:
        total += count
        count += 1
    return total
N = 5
result = sum_natural_number(N)
print("The sum of first", N ,"Natural numbers is :" , result)
#            or
# using formula 
def sum_natural_numbers(n):
     total=(n*(n+1)) /2
     return total
n=5
print("The sum of first " ,n,"natural numbers is",sum_natural_numbers(n))

