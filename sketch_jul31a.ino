#include "DHT.h"

// Pin and sensor type configuration
#define DHTPIN 2          // Digital pin connected to the DHT22 data pin
#define DHTTYPE DHT22     // DHT 22 (AM2302), DHT11 if you swap sensors

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(115200);
  dht.begin();         // Initialize the DHT22 sensor
}

void loop() {
  // Read humidity and temperature
  float humidity = dht.readHumidity();
  float temperature = dht.readTemperature(); // Celsius by default

  // Check if readings failed and exit early (to try again)
  if (isnan(humidity) || isnan(temperature)) {
    Serial.println("DHT22,ERROR");
  } else {
    // Send data in CSV protocol: DHT22,<temp>,<humidity>
    Serial.print("DHT22,");
    Serial.print(temperature, 2);   // two decimal places
    Serial.print(",");
    Serial.println(humidity, 2);
  }

  delay(10000); // Wait 10 seconds between readings
}