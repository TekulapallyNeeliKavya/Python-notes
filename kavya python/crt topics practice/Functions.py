#Example.
def greet():
    print("Welcome to Python Functions!")
greet()

#Passing parameters and arguments.
def greet_user(name):
    print("Hello,",name)
greet_user("hero")

#a)Positional arguments.
def add (a,b):
    print("Sum is :",a+b)
add(5,10)

#Key argument.
def introduce(name,age):
    print(f"My name is {name} and Iam {age} years old.")
introduce(age = 17,name = "kavya")

#b)Default arguments.
def greet(name = "Guest"):
    print("Hello,",name)
greet()
greet("ram")


#Problems:
#1)mul of a and b.
def mul_numbers(a,b):
    print("mul of a and b = ", a*b)
mul_numbers(int(input("Enter first number:")),int(input("Enter second number:")))

#2)even or odd.
def num(a):
    if a%2 == 0:
        print(f"{a} is an even number")
    else:
        print(f"{a} is an odd number")
num(int(input("Enter a number:")))

#3)Factorial.
def num(a):
    factorial = 1
    for i in range(1,a+1):
        factorial *= i
    print(f"factorial of {a} is : {factorial}")
num(int(input("Enter a number:")))

#4)Largest of 3 numbers.
n1 = int(input("Enter first number:"))
n2 = int(input("Enter second number:"))
n3 = int(input("Enter third number:"))
def largest_of_three(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c
print(largest_of_three(n1,n2,n3))
    
    
#5)Reverse string:
str = input("Enter a string:")
def reverse_string(s):
    return s[::-1]
print(reverse_string(str))
    

#6)number of vowels:
word = input("Enter a name:")
def count_vowels(word):
    vowels = ("a,e,i,o,u")
    count = 0
    for char in word:
        if char in vowels:
            count +=1
    return count
print(count_vowels(word))


















