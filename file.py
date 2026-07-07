

# f=open("demo.txt","r")

# data=f.read()
# data=f.readline()
# print(data)
# data=f.readline()
# print(data)
# print(type(data))


# f.write("My Short term goal is get a job in reputed company")
# f.close()

# f=open("sample.txt","w")
# daat=f.write("Hello Rutuja")
# f.close()



# import os
# os.remove("sample.txt")


# print("================Practice Questions===================")

# f=open("practice.txt","r")
# data=f.read()
# print(data)
# f.close()

# with open("practice1.txt","r") as f:
        # f.write("Hi everyone\nWe are learning file I/O\n")
        # f.write("using Java\nI Like java")

#         data=f.read()
# new_data=data.replace("java","Python")
# print(new_data)
# f.close()

# print("==============Search======================")
# word="learning"
# with open("practice1.txt") as f:
#     data=f.read()
#     if(data.find(word)):
#         print("Found")
#     else:
#         print("Not Found")

# print("==================Using Function==============")
# def check_word():
#     word="learning"
# with open("practice1.txt") as f:
#     data=f.read()
#     if(data.find(word)):
#         print("Found")
#     else:
#         print("Not Found")
# check_word()

# def check_word_lineByLine():
#     word="ps"
#     line_no=1
#     data=True
#     with open("practice1.txt","r")as f:
#         while data:
#             data=f.readline()
#             if(word in data):
#                 print(line_no)
#                 return
#             line_no+=1
#     return -1
# print(check_word_lineByLine())

print("=======Read File and Count A Even Number==============")