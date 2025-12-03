# 7
a = int(input("1-sonni kiriting: "))
b = int(input("2-sonni kiriting: "))
c = int(input("3-sonni kiriting: "))

eng_katta = max(a, b, c)
print("Eng katta son:", eng_katta)


# 8
yil = int(input("Yilni kiriting: "))

if (yil % 4 == 0 and yil % 100 != 0) or yil % 400 == 0:
    print("Kabisa yili")
else:
    print("Oddiy yil")



# 9
a = int(input("1-sonni kiriting: "))
b = int(input("2-sonni kiriting: "))
c = int(input("3-sonni kiriting: "))

eng_kichik = min(a, b, c)
print("Eng kichik son:", eng_kichik)


# 10
raqam = int(input("Raqam kiriting: "))

if raqam == 0:
    print("0")
elif raqam == 1:
    print("1")
else:
    print("Boshqa raqam")


# 11
a = int(input("1-tomonni kiriting: "))
b = int(input("2-tomonni kiriting: "))

if a == b:
    print("Kvadrat")
else:
    print("To‘rtburchak")

# 12
son = int(input("Son kiriting: "))

if son <= 100:
    print("Kichik yoki teng 100")
else:
    print("Katta")
