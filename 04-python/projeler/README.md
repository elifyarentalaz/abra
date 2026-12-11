# ABRA Python Projeleri

ABRA yazılım eğitiminde Python kısmı için yaptığım 4 projeyi bu klasöre koydum. Hepsi Python 3 ile yazıldı, her projenin klasöründe nasıl çalıştırılacağını anlattığım ayrı bir README var.

## Projeler

**1. Kümeler** (proje1_kumeler)
JSON dosyasından iki liste okuyup kümeye çeviriyor, birleşim, kesişim ve fark işlemlerini yapıyor. Sonuçları ve her işlemin süresini sonuc.json dosyasına kaydediyor.

**2. Kütüphane Yönetim Sistemi** (proje2_kutuphane)
ZeroMQ ile istemci-sunucu şeklinde çalışan, arayüzü PyQt5 ile yapılmış bir kütüphane programı. Kitap listeleme, arama, ekleme, ödünç alma ve iade etme yapılabiliyor. Veriler ornek.json dosyasında tutuluyor.

**3. Metin Analizi** (proje3_metin_analizi)
Bir metnin kelime sayısını, en çok geçen kelimesini, cümle sayısını ve ortalama kelime uzunluğunu buluyor. Kelime arayıp değiştirebiliyor, sonuçları operation_report.txt dosyasına yazıyor.

**4. Atbash Şifreleme** (proje4_atbash)
Türkçe karakterleri de destekleyen Atbash şifreleme. Dosyadaki metni şifreleyip çözüyor, işlem sürelerini rapor.txt dosyasına kaydediyor.

## Gerekenler

1, 3 ve 4. projeler için ekstra bir şey kurmaya gerek yok. 2. proje için:

    pip install pyzmq PyQt5
