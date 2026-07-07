# class Student:
#     name="Rutuja"

# s1=Student()
# print(s1.name)
# print(s1.name)

# class Car:
#     color="Blue"
#     model="mercedes"
#     def __init__(self,fullname):
#         # print(self)
#         self.name=fullname
#         print("Hello Rutuja ,How are you")

# c1=Car("Rutuja")
# print(c1.name)
# c2=Car("Karan")
# print(c2)
# # print(c1)
# # print(c1.color)
# # print(c1.model)

# class Student:
#     college_name="Sarda College"
#     name="Rutuja"
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks

#         print("Adding Nwe database..")
# s1=Student("Rutik",88)
# print(s1.name)


# Question -> Create Student class that take Name and marks of 3 subject as a argument of constructor then create a methode to print  the averge
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def get_avg(self):
        total=0
        for val in self.marks:
            total+=val
        print("hi",self.name,"Your Average  Score is...",total/len(self.marks))

s1=Student("Rutuja",[90,98,40])
s1.get_avg()