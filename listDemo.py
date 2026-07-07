# marks=[30,24,45,76,90,56,78,89,100]
# print(type(marks))
# print(marks[3])
# print (marks[1:5])
# print(marks.index(90))
# print(marks.count(100))
# marks.append(20)
# print(marks)
# print(len(marks))
# print(marks.reverse())
# marks.reverse()
# print(marks)
# print(marks.sort())
# marks.sort()
# print(marks)
# marks.sort(reverse=True)
# print(marks)


# wAP get 3 input from user and add in list

# movies=[]
# mov1=input("Enter 1st mov")
# mov2=input("Enter 2nd mov")
# mov3=input("Enter 3rd mov")
# movies.append(mov1)
# movies.append(mov2)
# movies.append(mov3)
# print(movies)


# list is palindrome  or not
list=[1,2,3,2,2]
copy_list=list.copy()
copy_list.reverse()
if list==copy_list:
    print("Palindrom")
else:
    print("Not Palindrome")