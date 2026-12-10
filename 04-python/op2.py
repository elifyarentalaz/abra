a = int(input("1. sayı: "))
b = int(input("2. sayı: "))
sonuc = a > b
print(f"a: {a} b: {b} den büyük müdür: {sonuc}")

sayi = int(input("sayı: "))
sonuc = (sayi % 2 == 0)
print(f"girilen sayı: {sayi} çift midir: {sonuc}")

not1 = float(input("1. not: "))
not2 = float(input("2. not: "))
not3 = float(input("3. not: "))
ortalama = (not1 + not2 + not3) / 3
sonuc = ortalama >= 50
print(f"ortalama: {ortalama} başarılı mı: {sonuc}")
