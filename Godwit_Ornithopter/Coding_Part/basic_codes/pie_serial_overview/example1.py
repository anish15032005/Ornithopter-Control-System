import serial
import time

ser = serial.Serial('/dev/ttyACM0', 9600)
time.sleep(2)

ser.write(b'M100\n')  # Tells Arduino to set motor speed to 100
ser.close()
