# 3. Login va parol tekshiruvi

username = input("Username kiriting: ")
password = input("Password kiriting: ")

if username == "" or password == "":
    print("Login yoki parol maydoni bo'sh!")
elif username == "admin" and password == "admin123":
    print("Admin panelga xush kelibsiz!")
elif username == "student" and password == "12345":
    print("O'quvchi kabinetiga xush kelibsiz!")
else:
    print("Login yoki parol noto'g'ri!")
