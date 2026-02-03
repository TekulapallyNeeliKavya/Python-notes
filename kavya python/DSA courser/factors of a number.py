num = int(input("Enter a number:"))
result = []
# for i in range (1,num +1):
#     if  num % i  == 0 :
#          result.append(i)
# print(result)

"""
TC : O(n)  where n i snumber of iterations
SC : O(K) where k is number of factors 
"""

#Better solution:
for i in range(1,(num//2)+1):
     if num%i == 0:
        result.append(i)
result.append(num)
print(result)

"""
TC: O(n/2) ~~ O(n)
SC: O(K)
"""
    
          
        
    