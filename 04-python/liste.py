markalar = ["Toyota","Bmw","Renault","Mercedes"]

sonuc = len(markalar)

sonuc = markalar[0]
sonuc = markalar[-1]

markalar[2] = "Togg"
sonuc = markalar

sonuc = "Togg" in markalar
sonuc = "Togg" not in markalar

sonuc = markalar[:2]

sonuc = markalar + ["Ford","Citroen"]

del markalar[-1]
sonuc = markalar

ogrenci1 = ["Elif","Yılmaz",2010,[70,80,90]]
ogrenci2 = ["Yaren","Kaya",2012,[70,70,80]]
ogrenci3 = ["Zeynep","Demir",2017,[60,60,90]]

ogrenciler = [ogrenci1,ogrenci2,ogrenci3]

yasElif = 2024 - ogrenciler[0][2]
yasYaren = 2024 - ogrenciler[1][2]
yasZeynep = 2024 - ogrenciler[2][2]

print(yasElif, yasYaren, yasZeynep)

notElif = (ogrenciler[0][3][0] + ogrenciler[0][3][1] + ogrenciler[0][3][2]) / 3
notYaren = (ogrenciler[1][3][0] + ogrenciler[1][3][1] + ogrenciler[1][3][2]) / 3
notZeynep = (ogrenciler[2][3][0] + ogrenciler[2][3][1] + ogrenciler[2][3][2]) / 3

print(notElif, notYaren, notZeynep)
