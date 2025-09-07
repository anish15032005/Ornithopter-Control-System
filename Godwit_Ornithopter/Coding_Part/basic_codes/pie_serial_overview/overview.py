import serial
#Opening the serial port
ser = serial.Serial('/dev/ttyACM0',9600)#port and baud rate
#/dev/ttyACM0 is common port for Arduino on Raspberry Pi
#9600 must match Arduino's Serial.begin(9600)

#Writing the data to Arduino
ser.write(b'Hello Arduino!')  # Sending a byte string to Arduino
ser.write("M150\n".encode()) # Sending a string command to Arduino, encoded to bytes

#Reading the data from Arduino
line = ser.readline().decode().strip() #Read one line, decode bytes to string, and strip whitespace

#Checking connection
ser.is_open  # Returns True if the serial port is open

#Closing the serial port
ser.close()  # Always close the port when done


#timing considerations
import time
time.sleep(2)  # Let Arduino reset and be ready

