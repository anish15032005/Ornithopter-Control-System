#include <Adafruit_MPU6050.h>
#include <Adafruit_Sensor.h>
#include <Wire.h>
#include <Servo.h>

Adafruit_MPU6050 mpu;

int x = 0;
int y = 0;

Servo servo1;
Servo servo2;

void setup() {
  Serial.begin(115200);
  Wire.begin();

  // Initialize MPU6050
  if (!mpu.begin()) {
    Serial.println("MPU6050 not found! Check wiring.");
    while (1) delay(10);
  }

  // Sensor configuration
  mpu.setAccelerometerRange(MPU6050_RANGE_8_G);
  mpu.setGyroRange(MPU6050_RANGE_500_DEG);
  mpu.setFilterBandwidth(MPU6050_BAND_184_HZ);
  delay(100);

  // Attach servos to pins
  servo1.attach(7);
  servo2.attach(6);

  // Set initial servo positions
  servo1.write(90);
  servo2.write(90);
}

void loop() {
  sensors_event_t a, g, temp;
  mpu.getEvent(&a, &g, &temp);

  x = a.acceleration.x;
  y = a.acceleration.y;

  unsigned long timestamp = millis();  // Get current time since program started

  Serial.print("[Time: ");
  Serial.print(timestamp);
  Serial.print(" ms] X: ");
  Serial.print(x);
  Serial.print(" | Y: ");
  Serial.println(y);

  // Tilt forward
  if (x < 10 && x > 0 && y < 4 && y > -4) {
    Serial.println("→ UP");
    servo1.write(map(x, 0, 10, 90, 180));
    servo2.write(map(x, 0, 10, 90, 0));
  }
  // Tilt backward
  else if (x > -10 && x < 0 && y < 4 && y > -4) {
    Serial.println("→ DOWN");
    servo1.write(map(x, -10, 0, 0, 90));
    servo2.write(map(x, -10, 0, 180, 90));
  }

  // Tilt right
  if (y < 10 && y > 0 && x < 4 && x > -4) {
    Serial.println("→ RIGHT");
    servo1.write(map(y, 0, 10, 90, 180));
    servo2.write(map(y, 0, 10, 90, 0));
  }
  // Tilt left
  else if (y > -10 && y < 0 && x < 4 && x > -4) {
    Serial.println("→ LEFT");
    servo1.write(map(y, -10, 0, 0, 90));
    servo2.write(map(y, -10, 0, 180, 90));
  }

  delay(100);
}
