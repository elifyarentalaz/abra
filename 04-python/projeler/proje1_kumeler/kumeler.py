import json
import time


def sure_olc(islem, a, b):
    baslangic = time.perf_counter()
    if islem == "birlesim":
        sonuc = a | b
    elif islem == "kesisim":
        sonuc = a & b
    else:
        sonuc = a - b
    bitis = time.perf_counter()
    return sonuc, bitis - baslangic


dosya_adi = input("JSON dosyasinin adi: ")

try:
    with open(dosya_adi, "r") as f:
        veri = json.load(f)
except FileNotFoundError:
    print("Dosya bulunamadi")
    exit()

a = set(veri["liste1"])
b = set(veri["liste2"])

birlesim, sure1 = sure_olc("birlesim", a, b)
kesisim, sure2 = sure_olc("kesisim", a, b)
a_fark_b, sure3 = sure_olc("fark", a, b)
b_fark_a, sure4 = sure_olc("fark", b, a)

print("A:", a)
print("B:", b)
print("Birlesim:", birlesim, "sure:", sure1)
print("Kesisim:", kesisim, "sure:", sure2)
print("A - B:", a_fark_b, "sure:", sure3)
print("B - A:", b_fark_a, "sure:", sure4)

sonuclar = {
    "birlesim": {"sonuc": list(birlesim), "sure": sure1},
    "kesisim": {"sonuc": list(kesisim), "sure": sure2},
    "A-B": {"sonuc": list(a_fark_b), "sure": sure3},
    "B-A": {"sonuc": list(b_fark_a), "sure": sure4}
}

with open("sonuc.json", "w") as f:
    json.dump(sonuclar, f, indent=4)

print("Sonuclar sonuc.json dosyasina kaydedildi")
