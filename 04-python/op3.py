yas = int(input("yaşınız: "))
veliIzni = input("veli izniniz var mı (e/h): ") == "e"
sonuc = (yas > 18) or veliIzni
print(f"işte çalışabilir mi: {sonuc}")

notu = int(input("ders notu: "))
sonuc = (notu >= 50) and (notu <= 100)
print(f"geçti mi: {sonuc}")

ortalama = float(input("not ortalaması: "))
zayif = input("zayıfınız var mı (e/h): ") == "e"
sonuc = (ortalama >= 70) and not zayif
print(f"teşekkür belgesi alabilir mi: {sonuc}")

onlisans = input("önlisans mezunu musunuz (e/h): ") == "e"
lisans = input("lisans mezunu musunuz (e/h): ") == "e"
sigara = input("sigara kullanıyor musunuz (e/h): ") == "e"
sonuc = (onlisans or lisans) and not sigara
print(f"işe girebilir mi: {sonuc}")

kayitliUsername = "elifyaren"
kayitliEmail = "elif@gmail.com"
kayitliParola = "1234"

kullanici = input("username ya da email: ")
parola = input("parola: ")
sonuc = (kullanici == kayitliUsername or kullanici == kayitliEmail) and (parola == kayitliParola)
print(f"giriş başarılı mı: {sonuc}")
