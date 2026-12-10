def harfNotu(ortalama):
    if ortalama >= 90:
        return "AA"
    elif ortalama >= 85:
        return "BA"
    elif ortalama >= 80:
        return "BB"
    elif ortalama >= 75:
        return "CB"
    elif ortalama >= 70:
        return "CC"
    elif ortalama >= 65:
        return "DC"
    elif ortalama >= 60:
        return "DD"
    elif ortalama >= 50:
        return "FD"
    else:
        return "FF"


def ortalamaHesapla(satir):
    satir = satir.strip()
    adSoyad, notlar = satir.split(":")
    notListesi = notlar.split(",")
    not1 = int(notListesi[0])
    not2 = int(notListesi[1])
    not3 = int(notListesi[2])
    ortalama = (not1 + not2 + not3) / 3
    return f"{adSoyad}: {ortalama:.2f} -> {harfNotu(ortalama)}\n"


def notGir():
    ad = input("öğrenci adı: ")
    soyad = input("öğrenci soyadı: ")
    not1 = input("1. not: ")
    not2 = input("2. not: ")
    not3 = input("3. not: ")

    with open("sinav_notlari.txt", "a", encoding="utf-8") as file:
        file.write(f"{ad} {soyad}:{not1},{not2},{not3}\n")
    print("not kaydedildi.")


def ortalamalariGoster():
    try:
        with open("sinav_notlari.txt", "r", encoding="utf-8") as file:
            for satir in file:
                print(ortalamaHesapla(satir), end="")
    except FileNotFoundError:
        print("henüz not girilmedi.")


def notlariKayitEt():
    try:
        with open("sinav_notlari.txt", "r", encoding="utf-8") as file:
            liste = []
            for satir in file:
                liste.append(ortalamaHesapla(satir))

        with open("sonuclar.txt", "w", encoding="utf-8") as file:
            for satir in liste:
                file.write(satir)
        print("sonuçlar sonuclar.txt dosyasına kaydedildi.")
    except FileNotFoundError:
        print("henüz not girilmedi.")


while True:
    print("1- Not Gir")
    print("2- Ortalamaları Göster")
    print("3- Notları Kayıt Et")
    print("4- Çıkış")
    islem = input("seçiminiz: ")

    if islem == "1":
        notGir()
    elif islem == "2":
        ortalamalariGoster()
    elif islem == "3":
        notlariKayitEt()
    elif islem == "4":
        break
    else:
        print("yanlış seçim yaptınız.")
