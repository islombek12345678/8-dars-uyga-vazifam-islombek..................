### **2. Yoshni tekshirish**

age = input("Yosh: ")

if age.isdigit():
    age = int(age)
    if age > 0 and age < 6:
        print("Bog'cha yoshida")
    elif age > 7 and age < 17:
        print("Maktab o'quvchisi")
    elif age > 18 and age < 23:
        print("Talaba")
    elif age > 24 and age < 60:
        print("Ishchi")
    elif age > 61 and age < 1000:
        print("Nafaqaxo'r")
else:
    print(f"son kiriting: {age} - bu son emas🤬")