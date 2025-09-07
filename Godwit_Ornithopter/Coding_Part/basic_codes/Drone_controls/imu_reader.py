#it will read the orientation data from imu(MPU6050/9250)
from mpu6050 import mpu6050
sensor = mpu6050(0x68)  # MPU6050 address

def get_pitch():
    accel = sensor.get_accel_data()
    pitch = accel['x']  # Assuming 'x' corresponds to pitch
    return pitch

