a = input("type your username here: ")
b = input("type your password here: ")
username = "ayush123"
password = "ayush321"
if(a == username):
    if(b == password):
        print("Access Granted !")
if a != username:
    if b != password:
        print("Access Denied !!!")
        