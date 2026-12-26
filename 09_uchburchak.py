# 9. Uchburchak mavjudligini aniqlash

a = int(input("Birinchi sonni kiriting: "))
b = int(input("Ikkinchi sonni kiriting: "))
c = int(input("Uchinchi sonni kiriting: "))

if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
    print("Uchburchak hosil qilish mumkin!")
else:
    print("Uchburchak hosil qilib bo'lmaydi!")