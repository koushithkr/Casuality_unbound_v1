HACKPAD KMK FIRMWARE (XIAO RP2040, matched to the schematic)

1. Download CircuitPython for "Seeeduino XIAO RP2040" from circuitpython.org
   (UF2 not included). Hold BOOT while plugging in, drag the UF2 to the drive.
2. Copy everything INSIDE the CIRCUITPY folder to the CIRCUITPY drive.

Key order follows the PCB Gerbers: edit the keymap as the keys sit on the board.
Knob turns the wrong way: swap D7 and D8 in code.py.

Sources: KMK (github.com/KMKfw/kmk_firmware); Adafruit SSD1306, Display Text
and NeoPixel libraries (github.com/adafruit).
