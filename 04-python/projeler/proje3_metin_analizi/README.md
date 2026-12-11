# Metin Analizi Projesi

Program bir metni alıp toplam kelime sayısını, en çok geçen kelimeyi, cümle sayısını ve ortalama kelime uzunluğunu buluyor. Sonra bir kelime aratıyor, kaç kere geçtiğini söylüyor ve isterseniz o kelimeyi başka bir kelimeyle değiştiriyor. Bütün sonuçları ve süreleri operation_report.txt dosyasına yazıyor.

Çalıştırmak için:

    python3 metin_analizi.py

Metni kendiniz yazabilir ya da 2'yi seçip ornek.txt dosyasını verebilirsiniz.

Sayarken şöyle yaptım:
- Noktalama işaretlerini kelimeden saymadım, sadece harf ve rakamlar kelime oluyor.
- Cümleleri nokta, ünlem ve soru işaretine göre ayırdım.
- Arama yaparken büyük küçük harfe bakmıyor ama kelimenin tam olması lazım, mesela "tost" aratınca "tostçu" sayılmıyor.
- Değiştirme yapılırsa metnin yeni hali guncel_metin.txt dosyasına kaydediliyor.
