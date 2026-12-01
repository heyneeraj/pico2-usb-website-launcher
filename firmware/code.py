# Raspberry Pi Pico 2 - USB Website Launcher
# CircuitPython + Adafruit HID
#
# Copy this file to the root of CIRCUITPY as code.py.
# Use only on your own, unlocked Windows PC or an authorized lab machine.

import time
import usb_hid

from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
from adafruit_hid.keycode import Keycode

WEBSITE = "https://www.neerajrajeev.in/"
STARTUP_DELAY = 7

# Wait for the host OS and USB HID interface to become ready.
time.sleep(STARTUP_DELAY)

kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

# Open the Windows Run dialog.
kbd.send(Keycode.GUI, Keycode.R)
time.sleep(1.5)

# Type the configured URL and launch it in the default browser.
layout.write(WEBSITE)
time.sleep(0.5)
kbd.send(Keycode.ENTER)

# Leave time for the browser to start, then ensure no keys remain held.
time.sleep(5)
kbd.release_all()
