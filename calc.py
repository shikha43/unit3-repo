def add(num1,num2):
    return num1+num2
def sub(num1,num2):
    return num1-num2
def multiply(num1,num2):
    return num1*num2
def divide(num1,num2):
    return num1/num2
print("Select any operation -\n" \
      "1. Add\n"\
      "2. Subtract\n"\
      "3. Multiply\n"\
      "4. Divide\n")
sel= int(input("select operation from 1,2,3,4 : "))
if sel==1:
    num1=int(input("enter first number: "))
    num2=int(input("enter second number: "))
    print(num1, "+", num2, "=", add(num1,num2))
elif sel==2:
    num1=int(input("enter first number: "))
    num2=int(input("enter second number: "))
    print(num1, "-", num2, "=", sub(num1,num2))
elif sel==3:
    num1=int(input("enter first number: "))
    num2=int(input("enter second number: "))
    print(num1, "*", num2, "=", multiply(num1,num2))
elif sel==4:
    num1=int(input("enter first number: "))
    num2=int(input("enter second number: "))
    print(num1, "/", num2, "=", divide(num1,num2))
else:
    print("invalid input")
