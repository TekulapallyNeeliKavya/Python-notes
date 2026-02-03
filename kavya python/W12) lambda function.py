#W12)1)
#lambda function to add 2 numbers
add = lambda x,y:x+y
print(add(5,4))

#W12)2)
#filter() function
n = [1,2,3,4,5]
even_num = list(filter(lambda x : x%2 == 0,n))
print("The even numbers are",even_num)

#W12)3)
#map() function
n = [10,20,30,40,50]
doubled_list = list(map(lambda x : x*2,n))
print("The doubled list is ",doubled_list)

#W12)4)
#reduce() function
from functools import reduce
n = [10,20,30,40,50]
sum = reduce(lambda x,y : x+y,n)
print(sum)