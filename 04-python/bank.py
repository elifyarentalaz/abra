hesap = {
    "ad": "Elif Yılmaz",
    "hesapNo": "13245678",
    "bakiye": 3000,
    "ekHesap": 2000
}


def bakiyeSorgula(hesap):
    print(f"bakiye: {hesap['bakiye']} TL")
    print(f"ek hesap limiti: {hesap['ekHesap']} TL")


def paraYatirma(hesap, miktar):
    hesap["bakiye"] += miktar
    print(f"{miktar} TL yatırıldı.")
    bakiyeSorgula(hesap)


def paraCekme(hesap, miktar):
    if hesap["bakiye"] >= miktar:
        hesap["bakiye"] -= miktar
        print(f"{miktar} TL çekildi.")
        bakiyeSorgula(hesap)
    else:
        toplam = hesap["bakiye"] + hesap["ekHesap"]
        if toplam >= miktar:
            cevap = input("bakiyeniz yetersiz. ek hesap kullanılsın mı (e/h): ")
            if cevap == "e":
                eksik = miktar - hesap["bakiye"]
                hesap["bakiye"] = 0
                hesap["ekHesap"] -= eksik
                print(f"{miktar} TL çekildi.")
                bakiyeSorgula(hesap)
            else:
                print("işlem iptal edildi.")
        else:
            print("bakiyeniz ve ek hesabınız yetersiz.")


def menu(hesap):
    print(f"hoş geldin {hesap['ad']}")
    while True:
        print("1- bakiye sorgula")
        print("2- para yatır")
        print("3- para çek")
        print("4- çıkış")
        secim = input("seçiminiz: ")

        if secim == "1":
            bakiyeSorgula(hesap)
        elif secim == "2":
            miktar = int(input("yatırılacak miktar: "))
            paraYatirma(hesap, miktar)
        elif secim == "3":
            miktar = int(input("çekilecek miktar: "))
            paraCekme(hesap, miktar)
        elif secim == "4":
            print("iyi günler.")
            break
        else:
            print("yanlış seçim yaptınız.")


menu(hesap)
