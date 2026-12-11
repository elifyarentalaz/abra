import time

kucuk = "abcçdefgğhıijklmnoöprsştuüvyz"
buyuk = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"


def atbash(metin):
    sonuc = ""
    for harf in metin:
        if harf in kucuk:
            sonuc += kucuk[len(kucuk) - 1 - kucuk.index(harf)]
        elif harf in buyuk:
            sonuc += buyuk[len(buyuk) - 1 - buyuk.index(harf)]
        else:
            sonuc += harf
    return sonuc


secim = input("1 - Sifrele\n2 - Sifre coz\nSecim: ")
giris = input("Okunacak dosya: ")

try:
    with open(giris, "r", encoding="utf-8") as f:
        metin = f.read()
except FileNotFoundError:
    print("Dosya bulunamadi")
    exit()

if secim == "1":
    islem = "Sifreleme"
    cikis = "sifreli.txt"
else:
    islem = "Sifre cozme"
    cikis = "cozulmus.txt"

baslangic = time.time()
sonuc = atbash(metin)
sure = time.time() - baslangic

with open(cikis, "w", encoding="utf-8") as f:
    f.write(sonuc)

with open("rapor.txt", "a", encoding="utf-8") as f:
    f.write("Islem: " + islem + "\n")
    f.write("Giris dosyasi: " + giris + "\n")
    f.write("Cikis dosyasi: " + cikis + "\n")
    f.write("Sure: " + str(sure) + " saniye\n\n")

print(sonuc)
print(islem, "tamamlandi, sonuc", cikis, "dosyasina yazildi")
print("Sure:", sure)
