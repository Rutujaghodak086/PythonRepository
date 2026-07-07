# class A:
#     varA="Welcome to class A"
# class B:
#     varB="Welcome to Class B"
# class C(A,B):
#     varC="Welcome to Class C"
# c1=C()
# print(c1.varC)
# print(c1.varA)
# print(c1.varB)


# Use a Dunder Function ex-__add__
# class Complex:
#     def __init__(self,real,img):
#         self.real=real
#         self.img=img
#     def show_Number(self):
#         print(self.real,"i +",self.img,"j")
#     def __add__(self,num2):
#         newReal=self.real+num2.real
#         newImg=self.img+num2.img
#         return Complex(newReal,newImg)
# num1=Complex(1,3)
# num1.show_Number()
# num2=Complex(4,6)
# num2.show_Number()
# num3=num1+num2
# num3.show_Number()

class Complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img
    def show_Number(self):
        print(self.real,"i +",self.img,"j")
    def __sub__(self,num2):
        newReal=self.real-num2.real
        newImg=self.img-num2.img
        return Complex(newReal,newImg)
num1=Complex(4,6)
num1.show_Number()
num2=Complex(2,4)
num2.show_Number()
print("_________")
num3=num1 -num2
num3.show_Number()