# Jetson Orin Nano Development Kit (Embedded)

The Jetson Orin Nano features three main pin headers for connecting various peripherals:
1.  **40-pin Expansion Header**: The primary header for GPIO, I2C, SPI, UART, and PWM.
2.  **24-pin CSI Connector**: Dedicated for camera connections.
3.  **M.2 Key E Slot**: For additional modules like WiFi/Bluetooth, LoRA, FPGA, GPS, 5G, etc.

This guide will focus primarily on the **40-pin Expansion Header**.

**Note on Pin Numbering:** The pin numbers mentioned throughout this documentation, and particularly in the Python code examples (which use `GPIO.BOARD` mode), refer to the physical hardware pin numbers on the 40-pin expansion header. This header has two columns, one for odd-numbered pins and one for even-numbered pins. You will typically find labels for pins 1, 2, 39, and 40 on the development kit to help with orientation.

For comprehensive details, refer to the official NVIDIA documentation:
- [Jetson Orin Series Developer Guide](https://docs.nvidia.com/jetson/archives/r35.3.1/DeveloperGuide/text/SO/JetsonOrinSeries.html)
- [Configuring the Jetson Expansion Headers](https://docs.nvidia.com/jetson/archives/r35.3.1/DeveloperGuide/text/HR/ConfiguringTheJetsonExpansionHeaders.html)

### Pin Configuration & Functionality

To view the current configuration of the pins and their modes, use the following command:

```bash
sudo python /opt/nvidia/jetson-io/config-by-pin.py
```

**Example Output:**

```text
Header 1 [default]: Jetson 40pin Header
  1: 3.3V
  2: 5V
  3: i2c8
  4: 5V
  5: i2c8
  6: GND
  7: unused
  8: uarta
  9: GND
 10: uarta
 11: unused
 12: unused
 13: spi3_sck
 14: GND
 15: pwm1
 16: spi3_cs1
 ...
 32: pwm7
 33: pwm5
 ...
Header 2: Jetson 24pin CSI Connector
  1: 3.3V
  2: i2c3
 ...
Header 3: Jetson M.2 Key E Slot
  1: GND
 ...
```

*Note: If a pin is listed as "unused" in the 40-pin header section, it means it is not assigned a special function (like SPI or PWM) and can be used as a standard GPIO.*

### Changing Pin Functionality (Jetson-IO)

To change the functionality of the pins (e.g., enabling PWM, configuring SPI, or setting up the camera), use the `jetson-io` tool:

```bash
sudo /opt/nvidia/jetson-io/jetson-io.py
```

*Ensure your terminal window is large enough (not zoomed in) to see the full UI.*

![Jetson IO Menu](../figures/embedded/jetson-io_menu.png)

#### Example: Configuring a Camera (CSI Connector)

For detailed instructions on configuring the Jetson expansion headers, including the CSI connector, refer to the official documentation: [Configuring the Jetson Expansion Headers](https://docs.nvidia.com/jetson/archives/r35.3.1/DeveloperGuide/text/HR/ConfiguringTheJetsonExpansionHeaders.html).

A typical workflow involves:
1.  Select **Configure Jetson 24pin CSI Connector**.
2.  Select **Configure for compatible hardware**.
3.  Choose your camera model (e.g., **Camera IMX219**).
4.  Select **Save pin changes**.
5.  **Crucially, you must select "Save and reboot" to apply the changes. If you only save without rebooting, no changes will take effect.**

### Prerequisites

To ensure the Python examples run correctly, install the `Jetson.GPIO` library:

```bash
sudo pip3 install --upgrade Jetson.GPIO
```

### Coding & Examples

You can find Python code examples in this directory (`embedded/`). All scripts dealing with hardware pins must be run with `sudo`.

#### GPIO Blink Example (`gpio_blink.py`)
This script blinks an LED connected to **Pin 15**.

```python
import Jetson.GPIO as GPIO
import time

pin = 15
GPIO.setmode(GPIO.BOARD)
GPIO.setup(pin, GPIO.OUT)

try:
    while True:
        GPIO.output(pin, GPIO.HIGH)  # LED ON
        time.sleep(0.5)
        GPIO.output(pin, GPIO.LOW)   # LED OFF
        time.sleep(0.5)
finally:
    GPIO.cleanup()
```

#### Troubleshooting: GPIO Output Warning

By default, pins are often configured as inputs. If you try to use a pin as a GPIO output (e.g., for blinking an LED) without updating the device tree, you might encounter this error:

```text
mind-jetson@ubuntu:~/embedded_codes$ sudo python test_gpio_blink.py
...
[WARNING] User requested output for channel "38", but it is set to input in pinmux.
...
This can be resolved *temporarily* (until next restart) by running:
    sudo busybox devmem 0x2434098 w 0x1006
```

**Fix:**
Run the `busybox devmem` command suggested in the warning message.

```bash
sudo busybox devmem 0x2434098 w 0x1006
```

*   **Note:** The hex address (`0x2434098`) varies by pin. Use the one provided in your specific error message.
*   **Persistence:** This fix is temporary and resets after a reboot. You may need a startup script if this is required permanently.
*   **Conflict Warning:** If you configure a pin for a special function (like PWM) using `jetson-io` and then run `busybox devmem` on it, it might break the special functionality. Only use `busybox` when you strictly need GPIO output on a stubborn pin.
