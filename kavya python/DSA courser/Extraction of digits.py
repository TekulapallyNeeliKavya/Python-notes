"""
Time complexity :
rate of increase in time with respect to increase in input size


1)always calculate worst case time complexity 
2)avoid constant values
3)avoid lower values

asymtotic notations(types of TC):
1)Big oh : worest case : more time
1)theta : average case : average time
1)omege : best case : less time

Space complexity:
auxilary space(extra space used to solve the problem) 
+ input space(space used to store the input)


growth order:
O(1) < O(logn) < O(n) < O(nlogn) < O(x^2) < O(x^3) < O(2^x) < O(n!)

O(1) : graph is straight line parallel to x-axis



"""








num = int(input("Enter a number:"))
while num >0 :
    last_digit = num%10
    print(last_digit)
    num = num//10



