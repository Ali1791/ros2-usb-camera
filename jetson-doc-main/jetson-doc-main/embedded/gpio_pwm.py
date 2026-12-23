import Jetson.GPIO as GPIO
import time

pin = 15
GPIO.setmode(GPIO.BOARD)
GPIO.setup(pin, GPIO.OUT)

# Create PWM instance on pin 15 with 1000 Hz frequency
pwm = GPIO.PWM(pin, 1000)
pwm.start(0)  # Start with 0% duty cycle (LED off)

try:
    while True:
        # Gradually increase brightness
        for duty_cycle in range(0, 101, 5):
            pwm.ChangeDutyCycle(duty_cycle)
            time.sleep(0.05)  # 20ms per step
        
        # Gradually decrease brightness
        for duty_cycle in range(100, -1, -5):
            pwm.ChangeDutyCycle(duty_cycle)
            time.sleep(0.05)  # 20ms per step
        
except KeyboardInterrupt:
    print("Exiting...")
finally:
    pwm.stop()
    GPIO.cleanup()
