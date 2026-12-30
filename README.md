# hackpad_phantom
hello guys:)
asualityUnbound

CasualityUnbound is a custom 3D-printable 15-key mechanical macropad designed in KiCad and Autodesk Fusion. It runs on a Seeed Studio XIAO-RP2040 paired with an MCP23017 I/O expander (0x20 over I2C on board.SDA/board.SCL). Fourteen switches hook into GPA0–GPA6 and GPB0–GPB6, skipping the output-only 7 pins, while the 15th switch and EC11 rotary encoder button connect directly to board.D1 and board.D2. Per-key SK6812MINI-E RGB LEDs run off board.D0, with optional I2C OLED support (SSD1306/SH1106). Everything drops into a 3D-printed Fusion tray modeled from the KiCad .STEP file, featuring a 2.5 mm floor, USB-C cutout, and 7 mm corner standoffs.

Firmware is KMK on CircuitPython—no compiling required, just edit and save. Flash the latest XIAO-RP2040 CircuitPython .uf2 via the RPI-RP2 bootloader drive, then copy kmk, boot.py, and code.py to CIRCUITPY. Add adafruit_mcp230xx, adafruit_bus_device, and neopixel.mpy to lib (plus adafruit_display_text and your OLED driver if needed).

The default gamepad layout maps 1–5, Q–T, and A–F with SPACE and KC.MUTE on the encoder click, alongside a RAINBOW wave capped at val_limit=100. Check direct_pins and num_pixels in code.py via Thonny or Mu Editor if you need to debug.

Licensed under the MIT License—fork it, tweak it, and build your own.

Good Website I got help from "https://www.tinkercad.com" (learnt basic cad modelling) and "claude.com" (for testing and automating certain tasks).
