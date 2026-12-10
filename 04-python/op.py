a, b, c = 4, 8, 12

x = int(input("1. sayı: "))
y = int(input("2. sayı: "))
sonuc = (x * y) - (a + b + c)
print(sonuc)

sonuc = c // b
print(sonuc)

sonuc = (a + b + c) % 7
print(sonuc)

sonuc = b ** a
print(sonuc)

a, *b, c = (2,4,6,8,13)
sonuc = c ** 3
print(sonuc)

a, b, *c = (2,4,6,8,13)
sonuc = c[0] + c[1] + c[2]
print(sonuc)
