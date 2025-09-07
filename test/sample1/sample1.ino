#include <Wire.h>
#include <Servo.h>
#define MPU 0x68  // I2C address of MPU6050

Servo servoPitch, servoRoll, servoYaw;

double AcX, AcY, AcZ;
double GyZ;
int pitchAngle, rollAngle;
float yawAngle = 90; // initial neutral yaw

void setup() {
  Serial.begin(9600);

  servoPitch.attach(9); // Pitch servo
  servoRoll.attach(8);  // Roll servo
  servoYaw.attach(7);   // Yaw servo

  Wire.begin();
  Wire.beginTransmission(MPU);
  Wire.write(0x6B);  // Wake up MPU6050
  Wire.write(0);
  Wire.endTransmission(true);
}

void loop() {
  readMPU();

  // Calculate pitch and roll angles
  pitchAngle = calculateAngle(AcY, AcX, AcZ); // Pitch from AcY
  rollAngle = calculateAngle(AcX, AcY, AcZ);  // Roll from AcX

  // Integrate gyroscope Z-axis to estimate yaw
  yawAngle += GyZ / 131.0 * 0.01; // GyZ in deg/sec; integrate over ~10ms
  yawAngle = constrain(yawAngle, 0, 179);     // Limit for servo

  // Map angles to servo positions
  int servoPitchVal = map(pitchAngle, -90, 90, 0, 179);
  int servoRollVal = map(rollAngle, -90, 90, 0, 179);
  int servoYawVal = (int)yawAngle;

  // Write to servos
  servoPitch.write(servoPitchVal);
  servoRoll.write(servoRollVal);
  servoYaw.write(servoYawVal);

  // Debug output
  Serial.print("Pitch: "); Serial.print(pitchAngle);
  Serial.print(" | Roll: "); Serial.print(rollAngle);
  Serial.print(" | Yaw: "); Serial.println(yawAngle);

  delay(10);
}

void readMPU() {
  Wire.beginTransmission(MPU);
  Wire.write(0x3B); // Start from ACCEL_XOUT_H
  Wire.endTransmission(false);
  Wire.requestFrom(MPU, 8, true); // Only need AccX/Y/Z and GyZ

  AcX = Wire.read() << 8 | Wire.read(); // AcX
  AcY = Wire.read() << 8 | Wire.read(); // AcY
  AcZ = Wire.read() << 8 | Wire.read(); // AcZ

  Wire.read(); // Skip GyX high
  Wire.read(); // Skip GyX low
  Wire.read(); // Skip GyY high
  Wire.read(); // Skip GyY low
  GyZ = Wire.read() << 8 | Wire.read(); // GyZ
}

int calculateAngle(double A, double B, double C) {
  double value = atan2(A, sqrt(B * B + C * C));
  return (int)(value * 180 / 3.14);
}
