#include <DHT.h>
#include <Adafruit_Sensor.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

String inputString = " ";
bool stringComplete = false
lampada = 5;

#define DHTPIN A1
#define DHTTYPE DHT11

DHT willian(DHTPIN, DHTTYPE);
LiquidCrystal_I2C maju(0x27, 16, 2);

void setup() {
  Serial.begin(115200);
  inputString.reserve(200);

  pinMode (lampada, OUTPUT);

  maju.init();
  maju.backlight();
  maju.print("👁 👄 👁");

}

void loop() {
  if(stringComplete){
    Serial.println("Diva Falando: ");
    Serial.println(inputString);

    if(inputString.startsWith("acenda")){
      digitalWrite(lampada, HIGH);
    }

    if(inputString.startsWith("apague")){
      digitalWrite(lampada, LOW);
    }
    if(inputString.startsWith("clima")){
      float temp=willian.readTemperature();
      int humi=willian.readHumidity();

      maju.clear();
      maju.setCursor(1,0);
      maju.print(temp);
      maju.setCursor(1,1);
      maju.print(humi);
      break
    }
    inputString = " ";
    stringComplete = false;
  }
}

    void serialEvent(){
      while (Serial.available()){
        char inChar = (char)Serial.read();
        inputString += inChar;
        if(inChar == '\n'){
          stringComplete = true
        }
      }
    }
