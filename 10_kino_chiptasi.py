# 10. Kino chipta narxini hisoblash

yosh = int(input("Yoshingizni kiriting: "))
kun = input("Hafta kunini kiriting: ")

if yosh < 0:
    print("Yosh noto'g'ri!")
elif yosh <= 6:
    narx = 0
elif yosh <= 17:
    narx = 15000
elif yosh <= 25:
    narx = 25000
elif yosh <= 60:
    narx = 35000
else:
    narx = 20000

if yosh >= 0:
    if kun.lower() == "yakshanba":
        narx = narx - narx * 20 / 100

    print("Chipta narxi:", narx, "so'm")