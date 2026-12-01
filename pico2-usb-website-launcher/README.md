# Raspberry Pi Pico 2 – USB Website Launcher

A small CircuitPython USB-HID demonstration for a Raspberry Pi Pico 2. When connected to an **unlocked Windows PC with the owner's permission**, it types a configured website address into the Windows Run dialog.

## Features
- Raspberry Pi Pico 2 + CircuitPython
- USB HID keyboard emulation
- Configurable website URL and startup delay
- Visible, non-destructive demonstration

## Hardware
- Raspberry Pi Pico 2
- USB data cable
- Windows 10/11 PC
- Internet connection

## Setup

1. Download the stable Raspberry Pi Pico 2 UF2 from:
   https://circuitpython.org/board/raspberry_pi_pico2/
2. Hold **BOOTSEL**, connect the Pico 2 to USB, then release BOOTSEL.
3. Copy the downloaded `.uf2` file to the `RPI-RP2` drive. Wait for `CIRCUITPY` to appear.
4. Download the CircuitPython library bundle matching your installed CircuitPython major/minor version:
   https://circuitpython.org/libraries
5. From the bundle's `lib` folder, copy the complete `adafruit_hid` folder to `CIRCUITPY/lib/adafruit_hid/`.
6. Copy `firmware/code.py` from this repository to the **root** of `CIRCUITPY` and rename it `code.py` if needed.
7. Edit `WEBSITE` in `code.py` to set your own URL.
8. Save, disconnect the Pico, close unsaved work, log in to your own Windows PC, and reconnect the Pico normally (do not hold BOOTSEL).

The script waits 7 seconds, opens Windows Run (`Win+R`), types the URL, and presses Enter. Keep the desktop unlocked and in a state where keyboard input is expected. Windows policies or endpoint security may block simulated input.

## Repository layout

```text
pico2-usb-website-launcher/
├── firmware/
│   └── code.py
├── libraries/
│   └── README.md
├── docs/
│   ├── installation.md
│   └── troubleshooting.md
├── .gitignore
├── LICENSE
└── README.md
```

## Safety
This is a visible keyboard-automation demo, not a stealth tool. Use only on computers you own or are explicitly authorized to test. Do not use it to bypass login, security controls, or user consent. The Pico does not unlock Windows; the user must already be signed in.

## Author
Neeraj Rajeev · BITCORE.LABS  
Website: https://www.neerajrajeev.in/  
GitHub: https://github.com/heyneeraj  
LinkedIn: https://linkedin.com/in/neerajrajeev
