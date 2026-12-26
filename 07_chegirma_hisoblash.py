# 7. Chegirma hisoblash

narx = float(input("Mahsulot narxini kiriting: "))
yosh = int(input("Yoshingizni kiriting: "))

if narx <= 0 or yosh < 0:
    print("Noto'g'ri ma'lumot kiritildi!")
elif yosh < 18:
    narx = narx - narx * 10 / 100
    print("Yakuniy narx:", narx)
elif yosh <= 60:
    print("Yakuniy narx:", narx)
else:
    narx = narx - narx * 15 / 100
    print("Yakuniy narx:", narx)