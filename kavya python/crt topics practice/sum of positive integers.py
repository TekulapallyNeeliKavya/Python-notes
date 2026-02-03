#sum of positive integers.
#using while loop.
N = int(input("Give a positive integer:"))
i = 1
sum = 0
while i<=N:
   sum +=i
   i +=1
print(f"sum of first {N} positive integers:{sum}")

#using for loop.
N = int(input("Give a positive integer:"))
sum = 0
for i in range (1,N+1):
   sum +=i
print(f"sum of first {N} positive integers:{sum}")





