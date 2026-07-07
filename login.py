username=input("Enter your username: ")
if len(username) < 5:
    print("InvalidUsername")
if len(username) >=5:
    print("Valid Username")
password=input("Enter your password: ")
if len(password)<8:
    print("Invalid Password")
if len(password)>=8:
    print("Valid Password")
if username=="admin" and password=="admin123":
    print("Login Successful")
if username!="admin" or password!="admin123":
    print("Login Failed")
    