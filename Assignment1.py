#1. Display Value , Type , Memory Address

rid = 217 

print("Registeration Id is :", rid)
print(type(rid))
print(id(rid))

#2.Difference 

a = 10 
b = 10

print("Address of Variable A is :" ,id(a))
print("Address of Variable B is :" ,id(b))

    #These 2 variables refer the same mem address as value nd type of variable is same 

a = [10]
b = [10]

print("Address of List A is :" ,id(a))
print("Address of List B is :" ,id(b))

    #These 2 list's address are diff as 2 list list have differennt memory allocation

#6 Accept two numbers from user nd print their addition , subtraction , multiplication , division

print("Enter Your First Number ")
number1 = int(input())

print("Enter Your Second Number ")
number2 = int(input())

print("Addition Of Both These Numbers Are", (number1 + number2))
print("Subtraction Of Both These Numbers Are", (number1 - number2))
print("Multiplication Of Both These Numbers Are", (number1 * number2))
print("Division Of Both These Numbers Are", (number1 / number2))

#9.Take users name nd age nd display

print("Enter Your Name")
name = input() 

print("Enter Your Age")
age = int(input()) 
age =age+1

print("Welcome : {name} , you will turn {age} next year")