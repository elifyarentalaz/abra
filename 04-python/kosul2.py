yazili1 = float(input("1. yazılı: "))
yazili2 = float(input("2. yazılı: "))
sozlu = float(input("sözlü: "))

ortalama = (yazili1 + yazili2 + sozlu) / 3

if 0 <= ortalama < 25:
    degerlendirme = 0
elif 25 <= ortalama < 45:
    degerlendirme = 1
elif 45 <= ortalama < 55:
    degerlendirme = 2
elif 55 <= ortalama < 70:
    degerlendirme = 3
elif 70 <= ortalama < 85:
    degerlendirme = 4
elif 85 <= ortalama <= 100:
    degerlendirme = 5
else:
    degerlendirme = "yanlış not girdiniz"

print(f"ortalama: {ortalama:.2f} değerlendirme: {degerlendirme}")
