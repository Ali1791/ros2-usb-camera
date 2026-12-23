import Jetson.GPIO as GPIO
import time

pin = 15
GPIO.setmode(GPIO.BOARD)
GPIO.setup(pin, GPIO.OUT)

try:
    while True:
        GPIO.output(pin, GPIO.HIGH)  # LED ON
        time.sleep(0.5)              # wait 0.5 seconds
        GPIO.output(pin, GPIO.LOW)   # LED OFF
        time.sleep(0.5)              # wait 0.5 seconds

except KeyboardInterrupt:
    print("Exiting...")
finally:
    GPIO.cleanup()
