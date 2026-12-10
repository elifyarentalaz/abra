import random


def yazdir(kelime, adet):
    for i in range(adet):
        print(kelime)


def dikdortgen(kisa, uzun):
    alan = kisa * uzun
    cevre = 2 * (kisa + uzun)
    return alan, cevre


def yazi_tura():
    sonuc = random.randint(0, 1)
    if sonuc == 0:
        return "yazı"
    else:
        return "tura"


def asal_sayilar(baslangic, bitis):
    asallar = []
    for sayi in range(baslangic, bitis + 1):
        if sayi < 2:
            continue
        asal = True
        for i in range(2, sayi):
            if sayi % i == 0:
                asal = False
                break
        if asal:
            asallar.append(sayi)
    return asallar


def bolenler(sayi):
    liste = []
    for i in range(1, sayi + 1):
        if sayi % i == 0:
            liste.append(i)
    return liste


yazdir("elif", 3)

alan, cevre = dikdortgen(4, 6)
print(f"alan: {alan} çevre: {cevre}")

print(yazi_tura())

print(asal_sayilar(1, 30))

print(bolenler(36))
