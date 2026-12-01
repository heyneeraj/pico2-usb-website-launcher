# Installation (Windows 10/11)

1. Download the stable Pico 2 UF2 from https://circuitpython.org/board/raspberry_pi_pico2/.
2. Hold BOOTSEL while connecting the Pico 2. Release BOOTSEL when `RPI-RP2` appears.
3. Copy the UF2 file to `RPI-RP2`; wait for `CIRCUITPY`.
4. Download the matching library bundle from https://circuitpython.org/libraries.
5. Copy `adafruit_hid` into `CIRCUITPY/lib/`.
6. Copy this repository's `firmware/code.py` to the root of `CIRCUITPY` as `code.py`.
7. Edit the `WEBSITE` variable if required.
8. Eject safely if shown, disconnect, then reconnect normally.

The host must be unlocked and signed in. The program does not bypass Windows sign-in or other security controls.
