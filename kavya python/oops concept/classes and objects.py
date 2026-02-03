# creating a class
class Student :          #Here Student is class
    name = "karan"

#creating an object 
s1 = Student()          #Here s1 is object having features of (class)Student.
print(s1.name)            

s2 = Student()          #here s2 is an another object having similar features as defined in class (Student).
print(s2.name)

class Car:
    colour = "blue" 
    brand = "mercedes"

car1 = Car()
print(car1.colour)
print(car1.brand)

#constructor:

class Student():
    college_name = "ABC college"        #class attribute
    name = "anonymous"                  #class attribute
    #default constructors:if we dont define this ,python takes defaultly
    def __init__(self):
        pass

    #parameterized constructors:contains extra parameters along with self
    def __init__ (self,fullname,marks):     #name,marks are instance attributes so defined using self key word
        self.name = fullname
        self.marks = marks
        print("adding new student in Database..")

s1 = Student("karan",90)        #this object exectues with the construtes which has similar parameters defined in class 
print(s1.name)  #prints karan
print(s1.marks)

s2 = Student("arjun",100)
print(s2.name,s2.marks)  #prints arjun 


#Methods:functions inside classes,and always should mention self keyword as parameters in that function definition
class Student:
    college_name = "ABC college"

    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def welcome(self):
        print("Welcome student,",self.name)

    def get_marks(self):
        return self.marks
    
s1 = Student("karan",97)
s1.welcome()
print(s1.get_marks())

#Q)create student class that takes name & marks of 3 subjects as arguments in constructor.Then create a method to print the average.
class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def average(self):
        sum = 0
        for val in self.marks:
            sum+= val
        print("hi", self.name,"your avg score is",sum/3)

s1 = Student('kavya',[97,98,99])
s1.average()
s1.name = "ironman"
s1.average()

#Static methods:methods which doesn't use self parameter and work at class level
class Student:
    @staticmethod #Decorator:uesd to tell that we are going to use static method
    def hello():
        print("hello")
s1 = Student()
s1.hello()
#static method is used to change behaviour of the normal function.


#Important concept of oops 1)Abstraction,2)Encapsulation,3)Inheritance,4)polymorphism
#1)Abstraction:Hiding the implementation details of a class and showing the essential features kto the user.
class Car():
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False

    def start(self):
        self.clutch = True
        self.acc = True
        print("car is started..")

car1 = Car()
car1.start()

#2) Encapsulation : Wraping data and functions into a single unit(object)
#means : storing all attributes and functions in a class and using it for an object


#Q)Create account class with 2 attributes - balance &account no. Create methods for debit,credit & printing the balance.
class Account:
    def __init__(self,bal,acc):
        self.balance = bal
        self.account_no = acc

    #debit method
    def debit(self,amount):
        self.balance -= amount
        print("Rs." , amount , "was debited")
        print("total balance = ", self.get_balance())

    #credit method
    def credit(self,amount):
        self.balance += amount
        print("Rs." , amount , "was credited")
        print("total balance = ", self.get_balance())
        

    #balance method
    def get_balance(self):
        return self.balance

acc1 = Account(134,12345)
acc1.debit(5)
acc1.credit(500)
acc1.credit(40000)
acc1.debit(100)

#del keyword:used to delete object properties or object itself.
class Student:
    def __init__(self,name):
        self.name = name

s1 = Student("kavya")
print(s1.name)