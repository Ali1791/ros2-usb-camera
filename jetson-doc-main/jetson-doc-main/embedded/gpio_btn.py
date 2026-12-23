import Jetson.GPIO as GPIO
import time

# Define pins
LED = 35
BTN = 36

GPIO.setmode(GPIO.BOARD)
GPIO.setup(LED, GPIO.OUT)
GPIO.setup(BTN, GPIO.IN, pull_up_down=GPIO.PUD_UP)  # Button with pull-up

try:
    while True:
        if GPIO.input(BTN) == GPIO.LOW:  # Button pressed
            GPIO.output(LED, GPIO.HIGH)
        else:
            GPIO.output(LED, GPIO.LOW)
        time.sleep(0.05)  # small debounce delay

except KeyboardInterrupt:
    print("Exiting...")
finally:
    GPIO.cleanup()

