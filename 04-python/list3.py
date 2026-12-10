ogrenciler = {
    101: {
        "Ad": "Elif",
        "Soyad" : "Yılmaz",
        "DogumYili" : 2010,
        "Notlar": (40,80,90)
    },
    102: {
        "Ad": "Yaren",
        "Soyad" : "Kaya",
        "DogumYili" : 2012,
        "Notlar": (80,80,80)
    },
    103: {
        "Ad": "Zeynep",
        "Soyad" : "Demir",
        "DogumYili" : 2017,
        "Notlar": (70,70,70)
    }
}

ogrenciNo = int(input('öğrenci no: '))
ogrenci = ogrenciler[ogrenciNo]
ortalama = (ogrenci["Notlar"][0] + ogrenci["Notlar"][1] + ogrenci["Notlar"][2]) / 3

print(f"{ogrenciNo} numaralı {ogrenci['Ad']} {ogrenci['Soyad']} isimindeki öğrencinin yaşı {2024 - ogrenci['DogumYili']} ve not ortalaması {ortalama}.")
