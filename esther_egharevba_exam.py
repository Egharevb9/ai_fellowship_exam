#question 1
def add(a,b):
    return a + b

def subtraction(a,b):
    return  a - b 

def multiplication(a,b):
    return a* b

def divistion(a,b):
    # return a /b
    try:
   
     return a/0
    except ZeroDivisionError:
      print("error can't be  divided by zero")

while True:
    options = input("enter\n1.add\n2.subtract\n3.multiplication\n4.Divistion\n5.exits")


    if options =="1":
        try:
            num_1 =int(input("Enter first number"))
            num_2 =int(input("Enter second number"))
        except ValueError:
            print("Invalid Inpute,Enter a number")
        print(f"{num_1}+ {num_2} = {add(num_1, num_2)}")
    elif options =="2":
        try:
            num_1 =int(input("Enter first number"))
            num_2 =int(input("Enter second number"))
        except ValueError:
            print("Invalid Inpute,Enter a number")
        print(f"{num_1}- {num_2} = {subtraction(num_1, num_2)}")
    elif options =="3":
        try:
            num_1 =int(input("Enter first number"))
            num_2 =int(input("Enter second number"))
        except ValueError:
            print("Invalid Inpute,Enter a number")
        print(f"{num_1}* {num_2} = {multiplication(num_1, num_2)}")
    elif options =="4":
        try:
            num_1 =int(input("Enter first number"))
            num_2 =int(input("Enter second number"))
        except ValueError:
            print("Invalid Inpute,Enter a number")
        print(f"{num_1}/ {num_2} = {divistion(num_1, num_2)}")
    elif options =="5":
        break
    else:
        print("Invalide options")



# question2


while True:
    user_input = input("Enter a number: ")
    if user_input == "exit":
        print("Goodbye!")
    else:
     break         # break out of loop
    
    num = int(user_input)   # convert to integer
    
    if num % 2 == 0:
        print("The number is even")
    else:
     print("The number is odd")




#  question3
while True:
     age = input("Enter your age : ")
     if age.lower() == "exit":
        print("Goodbye!")
        break
     try:
        age =int(age)
        if age >= 18:
            print("You can vote")
        else:
            print("You cannot vote")
     except:
        print("Invalid input")
