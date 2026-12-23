import serial
import time

ser = serial.Serial("/dev/ttyTHS1", 115200, timeout=1)

# Define the data for each port
port_data1 = [0b00001111, 0b01001111, 0b00101111, 0b00011111]  # first state
port_data2 = [0b11110000, 0b11111000, 0b11110100, 0b11110010]  # second state

try:
    while True:
        # Send first pattern
        for byte in port_data1:
            ser.write(bytes([byte]))
        time.sleep(5)

        # Send second pattern
        for byte in port_data2:
            ser.write(bytes([byte]))
        time.sleep(5)

except KeyboardInterrupt:
    print("Exiting...")
finally:
    ser.close()

