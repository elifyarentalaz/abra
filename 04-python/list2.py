customers = ["elifyilmaz","yarenkaya","zeynepdemir","aysecelik"]
order_totals = [12000,13000,5000,15000]

customers.append("elifyilmaz")
order_totals.append(5000)

sonuc = f"{customers[0]} isimli müşterinin sipariş toplamı {order_totals[0] + order_totals[4]} liradır"
sonuc = f"{customers[1]} isimli müşterinin sipariş toplamı {order_totals[1]} liradır"

customers.sort()

order_totals.sort()
order_totals.reverse()

sonuc = min(order_totals)
sonuc = max(order_totals)

sonuc = customers.count('elifyilmaz')

customers.remove('yarenkaya')
sonuc = customers

customers.clear()
order_totals.clear()

username = input('müşteri adı: ')
toplam = input('toplam: ')

customers.append(username)
order_totals.append(int(toplam))

print(customers, order_totals)
