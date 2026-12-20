#include <Wire.h>
#include <LiquidCrystal_I2C.h>
#include <Servo.h>

LiquidCrystal_I2C lcd(0x27, 20, 4);
Servo servo;

int potPin = A0;
int servoPin = 9;

int deger;
int aci;

void setup() {
  Serial.begin(9600);
  Serial.println("Program basladi");

  servo.attach(servoPin);

  lcd.init();
  lcd.backlight();
  lcd.setCursor(0, 0);
  lcd.print("Servo Kontrol");
}

void loop() {
  deger = analogRead(potPin);          // 0 - 1023
  aci = map(deger, 0, 1023, 0, 180);   // dereceye cevir
  servo.write(aci);

  lcd.setCursor(0, 1);
  lcd.print("Aci: ");
  lcd.print(aci);
  lcd.print((char)223);                // derece isareti
  lcd.print("  ");                     // eski rakamlari sil

  delay(100);
}
