# Atbash Şifreleme Projesi

Atbash yöntemiyle metin şifreleyip çözen bir program. Türk alfabesindeki 29 harfi kullandım, her harf alfabenin tersindeki harfle yer değiştiriyor (a ile z, b ile y, c ile v gibi). ç, ğ, ı, ö, ş, ü harfleri de şifreleniyor. Büyük harfler büyük, küçük harfler küçük kalıyor. Boşluklara, noktalama işaretlerine ve rakamlara dokunmuyor.

Çalıştırmak için:

    python3 atbash.py

Önce 1'i seçip girdi.txt yazınca şifreli metin sifreli.txt dosyasına yazılıyor. Sonra tekrar çalıştırıp 2'yi seçip sifreli.txt yazınca çözülmüş hali cozulmus.txt dosyasına çıkıyor. İkisi de aynı tabloyu kullandığı için çözülen metin baştaki metnin aynısı oluyor. Her işlemin süresi rapor.txt dosyasına ekleniyor.
