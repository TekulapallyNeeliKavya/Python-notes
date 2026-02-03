#default arguments
def name(name = "kavya"):
    print(name)
name()

#keyword arguments
def transport(vehicle,name):
    print("My",vehicle ,"name is", name)
transport(vehicle = "car",name = "lambo")

#positional arguments
def my_name(first_name,last_name):
    print("My name is ", first_name,last_name)
my_name("Hasini","Sammeta")

#keyword only arguments(*)
def name(*,name):
    print(name)
name(name = "Hasini")

#positional only arguments(/)
def name(name,/):
    print(name)
name("Hasini")

#both positional and keyword only arguments
def sum(a,b,/,*,c,d):
    print(a+b+c+d)
sum(2,3,c = 4 ,d = 2)
