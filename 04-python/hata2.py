def faktoriyel(x):
    if type(x) != int:
        raise TypeError("faktöriyel için tam sayı girmelisiniz.")
    if x < 0:
        raise ValueError("negatif sayıların faktöriyeli hesaplanamaz.")

    sonuc = 1
    for i in range(1, x + 1):
        sonuc *= i
    return sonuc


for deger in [5, -3, "abc", 0]:
    try:
        print(f"{deger}! = {faktoriyel(deger)}")
    except (TypeError, ValueError) as hata:
        print(f"hata: {hata}")


def parolaKontrol(parola):
    turkceKarakterler = "çğıöşüÇĞİÖŞÜ"
    for harf in parola:
        if harf in turkceKarakterler:
            raise ValueError("parola türkçe karakter içeremez.")
    return parola


parola = input("parola: ")
try:
    parolaKontrol(parola)
    print("geçerli parola.")
except ValueError as hata:
    print(f"hata: {hata}")
