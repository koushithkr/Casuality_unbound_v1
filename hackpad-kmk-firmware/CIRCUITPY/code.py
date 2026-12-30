import board
import busio

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.modules.layers import Layers
from kmk.modules.encoder import EncoderHandler
from kmk.extensions.media_keys import MediaKeys
from kmk.extensions.rgb import RGB, AnimationModes

from hackpad_scanner import HackpadScanner

# The display driver frees old buses on import, so import it BEFORE creating I2C
try:
    from kmk.extensions.display import Display, TextEntry
    from kmk.extensions.display.ssd1306 import SSD1306
except ImportError as e:
    Display = None
    print('OLED disabled:', e)

i2c = busio.I2C(board.SCL, board.SDA, frequency=400000)  # D5, D4

keyboard = KMKKeyboard()
keyboard.matrix = HackpadScanner(i2c)

encoder = EncoderHandler()
encoder.pins = ((board.D7, board.D8, None),)  # rot1 = A, rot2 = B
keyboard.modules = [Layers(), encoder]

keyboard.extensions.append(MediaKeys())
keyboard.extensions.append(RGB(
    pixel_pin=board.D0, num_pixels=15,
    val_limit=100,     # maximum brightness (of 255)
    val_default=50, hue_default=140,
    animation_mode=AnimationModes.STATIC,
))

FN = KC.MO(1)
___ = KC.TRNS

# Physical position -> schematic key, taken from the PCB Gerbers.
# (number = s-number minus 1; 15 = knob push)
keyboard.coord_mapping = [
    3,  0,  1,  9,  6,    # top row:    s4  s1  s2  s10 s7
    7,  8,  4,  13, 10,   # middle row: s8  s9  s5  s14 s11
    11, 12, 2,  5,  14,   # bottom row: s12 s13 s3  s6  s15
    15,
]

# Written as the keys sit on the board (USB at the back), then knob push.
keyboard.keymap = [
    [  # base layer
        KC.ESC,        KC.F13,        KC.F14,        KC.F15,        KC.BSPC,
        KC.LCTL(KC.C), KC.LCTL(KC.V), KC.LCTL(KC.X), KC.LCTL(KC.Z), KC.ENT,
        FN,            KC.MPRV,       KC.MPLY,       KC.MNXT,       KC.SPC,
        KC.MUTE,
    ],
    [  # hold FN
        KC.N1, KC.N2, KC.N3, KC.N4, KC.N5,
        KC.RGB_TOG, KC.RGB_VAI, KC.RGB_VAD, KC.RGB_HUI, KC.RGB_MODE_RAINBOW,
        ___,   KC.UP, KC.DOWN, KC.LEFT, KC.RIGHT,
        KC.HOME,
    ],
]

# (turn left, turn right) for each layer
encoder.map = [
    ((KC.VOLD, KC.VOLU),),
    ((KC.PGUP, KC.PGDN),),
]

# 0.91" 128x32 SSD1306. The keyboard still works if the OLED is missing.
try:
    while not i2c.try_lock():
        pass
    found = i2c.scan()
    i2c.unlock()
    print('I2C devices:', [hex(a) for a in found])
    driver = SSD1306(i2c=i2c)
    if 0x3C not in found:
        raise RuntimeError('no OLED at 0x3C')

    keyboard.extensions.append(Display(
        display=driver, width=128, height=32,
        entries=[
            TextEntry(text='HACKPAD', x=0, y=0),
            TextEntry(text='Layer: BASE', x=0, y=18, layer=0),
            TextEntry(text='Layer: FN', x=0, y=18, layer=1),
        ],
    ))
except Exception as e:
    print('OLED disabled:', e)

if __name__ == '__main__':
    keyboard.go()
