


# In for loops, we can use the range() function to generate a sequence of numbers. The range() function can take one, two, or three arguments:
#    in for loop index start with by defualt 0 and increment by 1.

 
# use for End Value example:10 is end value and 0 is start value and increment by 1.
# for x in range(10):
#     print(x)

# use for Start and End Value example: 1 is start value and 10 is end value and increment by 1.
# for x in range(1,10):
#     print(x)
 
# use for Start, End and Increment Value example: 1 is start value and 10 is end value and increment by 2.
    # use decrement value example: 10 is start value and 1 is end value and decrement by 1.
# for x in range(10,1,-1):
#     print(x)

# odd numbers from 1 to 10 using for loop and range() function with increment value of 2.
# 2 is step value and 1 is start value and 10 is end value.
# step value is not start with 0
# for x in range(1,10,2):
#     print(x)

    # even numbers
# for i in range(2,11,2):
#         print(i)    

# using logic
# for i in range(1,11):
#         if i%2==0:
#                 print(i)

# for i in range(1,11):
#     if i%2!=0:
#         print(i)

# for i in range(1,201):
#     if i%3==0 and i%5==0 and i%7==0:
#         print(i)

# for i in range(1,101):
#     if i%3==0 and i%5==0:
#         print(i)

# sum=0
# for i in range(1,11):
#     sum=sum+i
# print("sum of first 10 natural numbers is:",sum)

# sum=0
# for i in range(1,11):
#     if i%2==0:
#         sum=sum+i
# print("sum of first 10 even numbers is:",sum)

# sum=0
# for i in range(1,11):
#     if i%2!=0:
#         sum=sum+i
# print("sum of first 10 odd numbers is:",sum)

# table
# num=int(input("Enter any Number..."))
# for i in range(1,11):
#     print(num,"*",i,"=",num*i)

# table controle
# num=int(input("Enter any Number..."))
# if num<=0:
#     print("Please Enter Valid number")
# else:
#     for i in range(1,11):
#         print(num,"*",i,"=",num*i)
# n=int(input("Enter any Number"))
# factorial=0
# for i in range(1,11):
#     print(i*n)

# sum

# n=int(input("Enter a number"))
# sum=0
# for i in range(1,n+1):
#     sum+=i
# print(sum)


# Factorial
n=int(input("Enter any number"))
factorial=1
for i in range(1,1+n):
    factorial*=i
print(factorial)