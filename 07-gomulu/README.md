# Servo Motor Açı Kontrolü

Bu projede Wokwi'de STM32 NUCLEO-C031C6 kartı ile servo motoru kontrol ettim. Potansiyometreyi çevirince servo 0-180 derece arasında dönüyor, açı da LCD ekranda yazıyor. Program açılınca UART'tan bir kez "Program basladi" mesajı gidiyor.

Simülasyon: https://wokwi.com/projects/483952570228438017

Linke girip yeşil tuşa basınca çalışıyor.

## Bağlantılar

- Potansiyometre: A0
- Servo: D9
- LCD: SDA D14, SCL D15
- Logic Analyzer: D0, PA2 (UART TX)

![devre](devre_semasi.jpg)

## UART

9600 baud, 8N1 kullandım. Logic Analyzer kaydı wokwi-logic.vcd dosyasında, çözülmüş hali aşağıda.

![uart](uart_analizi.jpg)
