yakitTipi = input("yakıt tipi (benzin, dizel, lpg): ").lower()
mesafe = float(input("mesafe (km): "))
tuketim = float(input("100 km'de yakılan yakıt (litre): "))

litre = mesafe * tuketim / 100

if yakitTipi == "benzin":
    masraf = litre * 39.35
    print(f"benzin masrafı: {masraf:.2f} TL")
elif yakitTipi == "dizel":
    masraf = litre * 41.71
    print(f"dizel masrafı: {masraf:.2f} TL")
elif yakitTipi == "lpg":
    masraf = litre * 20.28
    print(f"lpg masrafı: {masraf:.2f} TL")
else:
    print("yanlış yakıt tipi girdiniz.")

yazili1 = float(input("1. yazılı: "))
yazili2 = float(input("2. yazılı: "))
sozlu = float(input("sözlü: "))

ortalama = (yazili1 + yazili2 + sozlu) / 3

if ortalama >= 0 and ortalama < 25:
    print(f"ortalama: {ortalama:.2f} değerlendirme: 0")
elif ortalama >= 25 and ortalama < 45:
    print(f"ortalama: {ortalama:.2f} değerlendirme: 1")
elif ortalama >= 45 and ortalama < 55:
    print(f"ortalama: {ortalama:.2f} değerlendirme: 2")
elif ortalama >= 55 and ortalama < 70:
    print(f"ortalama: {ortalama:.2f} değerlendirme: 3")
elif ortalama >= 70 and ortalama < 85:
    print(f"ortalama: {ortalama:.2f} değerlendirme: 4")
elif ortalama >= 85 and ortalama <= 100:
    print(f"ortalama: {ortalama:.2f} değerlendirme: 5")
else:
    print("yanlış not girdiniz.")
