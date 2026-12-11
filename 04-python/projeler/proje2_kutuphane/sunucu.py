import json
import zmq


def dosya_oku():
    with open("ornek.json", "r", encoding="utf-8") as f:
        return json.load(f)


def dosya_yaz(veri):
    with open("ornek.json", "w", encoding="utf-8") as f:
        json.dump(veri, f, indent=4, ensure_ascii=False)


def kitap_bul(veri, isbn):
    for kitap in veri["kitaplar"]:
        if kitap["isbn"] == isbn:
            return kitap
    return None


def listele(istek):
    veri = dosya_oku()
    return {"durum": True, "mesaj": "Kitaplar listelendi", "kitaplar": veri["kitaplar"]}


def ara(istek):
    veri = dosya_oku()
    kelime = istek["kelime"].lower()
    sonuc = []
    for kitap in veri["kitaplar"]:
        if kelime in kitap["ad"].lower() or kelime in kitap["yazar"].lower():
            sonuc.append(kitap)
    if len(sonuc) == 0:
        return {"durum": False, "mesaj": "Kitap bulunamadi"}
    return {"durum": True, "mesaj": "Arama tamamlandi", "kitaplar": sonuc}


def ekle(istek):
    veri = dosya_oku()
    if istek["ad"] == "" or istek["yazar"] == "" or istek["isbn"] == "":
        return {"durum": False, "mesaj": "Bos alan birakmayin"}
    if not istek["adet"].isdigit() or int(istek["adet"]) == 0:
        return {"durum": False, "mesaj": "Adet pozitif bir sayi olmali"}
    if kitap_bul(veri, istek["isbn"]) != None:
        return {"durum": False, "mesaj": "Bu ISBN zaten kayitli"}

    kitap = {"isbn": istek["isbn"], "ad": istek["ad"], "yazar": istek["yazar"], "adet": int(istek["adet"])}
    veri["kitaplar"].append(kitap)
    dosya_yaz(veri)
    return {"durum": True, "mesaj": "Kitap eklendi"}


def odunc_al(istek):
    veri = dosya_oku()
    kitap = kitap_bul(veri, istek["isbn"])
    if kitap == None:
        return {"durum": False, "mesaj": "Kitap bulunamadi"}
    if istek["kisi"] == "":
        return {"durum": False, "mesaj": "Kisi adi bos olamaz"}
    if kitap["adet"] == 0:
        return {"durum": False, "mesaj": "Kitap stokta yok"}

    kitap["adet"] -= 1
    veri["oduncler"].append({"isbn": istek["isbn"], "kisi": istek["kisi"]})
    dosya_yaz(veri)
    return {"durum": True, "mesaj": "Kitap odunc alindi"}


def iade_et(istek):
    veri = dosya_oku()
    kitap = kitap_bul(veri, istek["isbn"])
    if kitap == None:
        return {"durum": False, "mesaj": "Kitap bulunamadi"}

    for kayit in veri["oduncler"]:
        if kayit["isbn"] == istek["isbn"] and kayit["kisi"] == istek["kisi"]:
            veri["oduncler"].remove(kayit)
            kitap["adet"] += 1
            dosya_yaz(veri)
            return {"durum": True, "mesaj": "Kitap iade edildi"}

    return {"durum": False, "mesaj": "Odunc kaydi bulunamadi"}


context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:7342")
print("Sunucu calisiyor...")

while True:
    istek = json.loads(socket.recv_string())
    print("Istek:", istek)

    if istek["islem"] == "listele":
        cevap = listele(istek)
    elif istek["islem"] == "ara":
        cevap = ara(istek)
    elif istek["islem"] == "ekle":
        cevap = ekle(istek)
    elif istek["islem"] == "odunc":
        cevap = odunc_al(istek)
    elif istek["islem"] == "iade":
        cevap = iade_et(istek)
    else:
        cevap = {"durum": False, "mesaj": "Gecersiz islem"}

    socket.send_string(json.dumps(cevap))
