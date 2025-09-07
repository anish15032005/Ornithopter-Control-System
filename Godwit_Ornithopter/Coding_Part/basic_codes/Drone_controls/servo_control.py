#It will send PWM signals to the motors/servos to control the drone's movement.
import RPi.GPIO as GPIO #This library can't be installed on regular windows or other OS, write and run this code on Raspberry Pi
import time

servo_pin = 18  # GPIO pin for the servo control
GPIO.setmode(GPIO.BCM)  # Use BCM GPIO numbering
GPIO.setup(servo_pin, GPIO.OUT)  # Set the servo pin as an output
pwm = GPIO.PWM(servo_pin, 50)  # Initialize PWM on the servo pin at 50Hz
pwm.start(0)  # Start PWM with a duty cycle of 0%

def move_servo(duty):
    pwm.ChangeDutyCycle(duty)  # Change the duty cycle to move the servo
    time.sleep(0.05)  # Allow time for the servo to move
    
