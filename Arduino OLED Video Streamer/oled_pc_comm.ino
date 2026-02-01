#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

Adafruit_SSD1306 display(128, 64, &Wire, -1);

void setup() {
  Serial.begin(115200);
  if(!display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) { for(;;); }
  
  Wire.setClock(400000); 
  display.clearDisplay();
  display.display();
  
  // Clear buffer and signal Python
  while(Serial.available() > 0) Serial.read();
  Serial.print('R'); 
}

void loop() {
  if (Serial.available() > 0) {
    if (Serial.read() == 'S') {
      // Read directly into the OLED's own memory buffer
      uint8_t* buf = display.getBuffer();
      // Wait for all bytes to arrive
      Serial.readBytes((char*)buf, 1024);
      
      display.display();
      Serial.print('R'); // Signal Python we are ready
    }
  }
}