# Troubleshooting

- **No CIRCUITPY drive:** Confirm the board is Pico 2 (not Pico 2 W), use a known data-capable USB cable, and reinstall the correct Pico 2 UF2.
- **ImportError for adafruit_hid:** Confirm the complete `adafruit_hid` folder is at `CIRCUITPY/lib/adafruit_hid/` and matches the installed CircuitPython bundle version.
- **Nothing happens:** Open the CircuitPython serial console or Thonny and inspect the error output. Confirm the PC is unlocked and Windows is at the desktop.
- **Wrong characters:** The example uses a US keyboard layout. Host keyboard layout differences can affect punctuation.
- **Run dialog does not appear:** Test USB keyboard support separately with a harmless local typing test and check whether endpoint security or Windows policy blocks simulated input.
- **Website does not load:** Confirm internet access and verify the URL in a normal browser.

Do not test on systems without the owner's explicit permission.
