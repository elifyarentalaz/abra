import re
import time

secim = input("1 - Metin yaz\n2 - Dosyadan oku\nSecim: ")

if secim == "1":
    metin = input("Metni girin: ")
else:
    dosya_adi = input("Dosya adi: ")
    try:
        with open(dosya_adi, "r", encoding="utf-8") as f:
            metin = f.read()
    except FileNotFoundError:
        print("Dosya bulunamadi")
        exit()

baslangic = time.time()
kelimeler = re.findall(r"\w+", metin.lower())
toplam_kelime = len(kelimeler)
if toplam_kelime == 0:
    print("Metinde hic kelime yok")
    exit()

sayilar = {}
for k in kelimeler:
    sayilar[k] = sayilar.get(k, 0) + 1
en_sik = max(sayilar, key=sayilar.get)

cumle_sayisi = 0
for c in re.split(r"[.!?]", metin):
    if c.strip() != "":
        cumle_sayisi += 1

toplam_harf = 0
for k in kelimeler:
    toplam_harf += len(k)
ortalama = toplam_harf / toplam_kelime
analiz_suresi = time.time() - baslangic

print("Toplam kelime:", toplam_kelime)
print("En sik kelime:", en_sik, "(" + str(sayilar[en_sik]) + " kez)")
print("Cumle sayisi:", cumle_sayisi)
print("Ortalama kelime uzunlugu:", round(ortalama, 2))

aranan = input("\nAranacak kelime: ")
baslangic = time.time()
eslesme = len(re.findall(r"\b" + aranan + r"\b", metin, re.IGNORECASE))
arama_suresi = time.time() - baslangic
print(aranan, "kelimesi", eslesme, "kez geciyor")

yeni_kelime = "-"
degisen = 0
degistirme_suresi = 0
if eslesme > 0:
    cevap = input("Degistirmek ister misiniz? (e/h): ")
    if cevap == "e":
        yeni_kelime = input("Yeni kelime: ")
        baslangic = time.time()
        metin, degisen = re.subn(r"\b" + aranan + r"\b", yeni_kelime, metin, flags=re.IGNORECASE)
        degistirme_suresi = time.time() - baslangic
        with open("guncel_metin.txt", "w", encoding="utf-8") as f:
            f.write(metin)
        print(degisen, "kelime degistirildi, guncel_metin.txt dosyasina kaydedildi")

with open("operation_report.txt", "w", encoding="utf-8") as f:
    f.write("Toplam kelime sayisi: " + str(toplam_kelime) + "\n")
    f.write("En sik kullanilan kelime: " + en_sik + "\n")
    f.write("Cumle sayisi: " + str(cumle_sayisi) + "\n")
    f.write("Ortalama kelime uzunlugu: " + str(round(ortalama, 2)) + "\n")
    f.write("Aranan kelime: " + aranan + "\n")
    f.write("Eslesme sayisi: " + str(eslesme) + "\n")
    f.write("Yeni kelime: " + yeni_kelime + "\n")
    f.write("Degistirilen kelime sayisi: " + str(degisen) + "\n")
    f.write("Analiz suresi: " + str(analiz_suresi) + "\n")
    f.write("Arama suresi: " + str(arama_suresi) + "\n")
    f.write("Degistirme suresi: " + str(degistirme_suresi) + "\n")

print("Rapor operation_report.txt dosyasina yazildi")
