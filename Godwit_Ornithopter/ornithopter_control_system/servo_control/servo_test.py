# servo_test.py - Control servo using Raspberry Pi GPIO
import RPi.GPIO as GPIO
import time

servo_pin = 18
GPIO.setmode(GPIO.BCM)
GPIO.setup(servo_pin, GPIO.OUT)
pwm = GPIO.PWM(servo_pin, 50)
pwm.start(7.5)

try:
    while True:
        pwm.ChangeDutyCycle(6.5)
        time.sleep(1)
        pwm.ChangeDutyCycle(8.5)
        time.sleep(1)
except KeyboardInterrupt:
    pwm.stop()
    GPIO.cleanup()