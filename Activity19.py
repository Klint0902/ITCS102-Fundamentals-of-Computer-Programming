from getpass import getpass
isLogin = False
loginattempt = 0

u = "klint"
p = "roi"


while isLogin == False:
    username = input("Please enter your username: ")
    password = getpass("Please enter your password: ")

    if username == u and password == p:
        print("Login attempt successfuly")
        print("Total Login Attempts", loginattempt)
        isLogin = True

    else:
        print("Incorrect Username and Password")
        loginattempt += 1
        isLogin = False