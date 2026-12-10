from db import urunler


def urunEkle(urunAdi, fiyat):
    urun = {
        "id": len(urunler) + 1,
        "urunAdi": urunAdi,
        "fiyat": fiyat
    }
    urunler.append(urun)


def urunGuncelle(id, urunAdi, fiyat):
    for urun in urunler:
        if urun["id"] == id:
            urun["urunAdi"] = urunAdi
            urun["fiyat"] = fiyat


def urunleriGetir():
    for urun in urunler:
        print(f"{urun['id']} - {urun['urunAdi']}: {urun['fiyat']} TL")
