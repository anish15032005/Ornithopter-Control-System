# read_imu.py - Reads IMU data using MPU6050
import smbus2
import time

def read_pitch_from_imu():
    # Replace with actual MPU6050 register reading code
    return 0  # Placeholder value

if __name__ == "__main__":
    while True:
        pitch = read_pitch_from_imu()
        print(f"Pitch: {pitch:.2f} degrees")
        time.sleep(0.1)