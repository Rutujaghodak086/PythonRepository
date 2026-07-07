# print("Hello")

# name=input("Enter a Name:-")
# age=int(input("Enter Your Age:-"))
# clg=input("Enter Your College Name:-")
# print(name)
# print(age)
# print(clg)

# print("===============Swap============")
# num1=int(input("Enter a First Number:-"))
# num2=int(input("Enter Second Number:-"))
# print("Number After Swapping")
# print("num1",num1)
# print("num2",num2)
# num1=num1+num2
# num2=num1-num2
# num1=num1-num2
# print("Number Before Swapping")
# print("num1",num1)
# print("num2",num2)

print("==========Simple Calculater=================")
num1=int(input("Enter 1st Number"))
num2=int(input("Enter 2nd Number"))
op=input("Enter a Operater(+,-,*,/,%) ")
if(op=='+'):
    print("Result",num1+num2)
elif(op=='-'):
    print("Result",num1-num2)
elif(op=='*'):
    print("Result",num1*num2)
elif(op=='/'):
    print("Result",num1/num2)
elif(op=='%'):
    print("Result",num1%num2)
else:
    print("Invalid Input Plase Enter Valid Input")


print("========================Factorial=============================")

n=int(input("Enter your Number"))
factorial=1
for i in range(1,n+1):
    factorial=factorial*i
print(factorial)


print("================Area of Rectangale==========")
length=int(input("Enter length:-"))
higth=int(input("Enter A Higth:-"))
area=length*higth
print("Area;-",area)

print("===========Even or Odd===============")
n=int(input("Enter a Number:-"))
if n%2==0:
    print("Even Number")
else:
    print("Odd Number")

print("========Fibonecces Serice===============")
n=int(input("Enter a Numer"))
a,b=0,1
print("Fibonecces Serice")
for i in range (n):
    print(a,end=" ")
    a,b=b,a+b


print("=====Reverce String And Palindrome=====")
s=input("Enter A String:-")
reverce=s[::-1]
print("original:-",s)
print("reverce:-",reverce)
if s==reverce:
    print("Palindrome")
else:
    print("Non Palindrome")


print("=======Largest  element in the list")
number=[10,67,55,45,5]
largest=number[0]
for i in number:
    if i>largest:
        largest=i
        
# largest=max(number)

print("Largest Number:-",largest)


