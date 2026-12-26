# 6. Telefon raqamini tekshirish

telefon = input("Telefon raqamini kiriting: ")

if telefon.startswith("+998") and len(telefon) == 13 and telefon[1:].isdigit():
    print("Telefon raqami to'g'ri!")
else:
    print("Telefon raqami noto'g'ri!")