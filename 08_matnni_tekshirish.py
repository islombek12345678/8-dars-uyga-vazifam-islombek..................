# 8. Matnni tekshirish

matn = input("Matn kiriting: ").lower()

topildi = False

if matn.startswith("salom"):
    print("Salomlashuv mavjud")
    topildi = True

if matn.endswith("xayr"):
    print("Xayrlashuv mavjud")
    topildi = True

if "python" in matn:
    print("Python haqida gap ketmoqda")
    topildi = True

if not topildi:
    print("Kerakli so'z topilmadi")
