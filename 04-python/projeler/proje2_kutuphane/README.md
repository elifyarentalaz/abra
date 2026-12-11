# Kütüphane Yönetim Sistemi

ZeroMQ ve PyQt5 kullanarak yaptığım bir kütüphane programı. İstemci ve sunucu ayrı dosyalar. İstemcideki arayüzden kitapları listeleyebiliyor, kitap adı ya da yazara göre arama yapabiliyor, yeni kitap ekleyebiliyor, ödünç alıp iade edebiliyorsunuz. İstemci isteği json olarak sunucuya gönderiyor, sunucu da ornek.json dosyasını güncelleyip cevap dönüyor.

Önce kütüphaneleri kurmak lazım:

    pip install pyzmq PyQt5

Sonra önce sunucuyu, ayrı bir terminalde de istemciyi açıyoruz:

    python3 sunucu.py
    python3 istemci.py

Ödünç alırken ve iade ederken kitabın ISBN numarasını ve kişinin adını yazmak gerekiyor. Sunucuyu açmadan istemciyi açarsanız program donuyor, o yüzden sıraya dikkat edin.
