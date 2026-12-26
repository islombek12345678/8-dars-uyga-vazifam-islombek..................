### **4. Email manzilini tekshirish**

email = input("Email kiriting: ")

if "@" in email and (email.endswith(".com") or email.endswith(".uz")) and email == email.strip():
    print("Email to'g'ri!")
else:
    print("Email noto'g'ri!")