# Keys 0-13: s1-s14 on the MCP23017. Key 14: s15 on D6.
# Key 15: knob push switch, wired between D9 (S1) and D10 (S2).
import board
import digitalio
import keypad
from supervisor import ticks_ms

from kmk.scanners import Scanner

ADDR = 0x20  # A0, A1, A2 to GND
GPPUA, GPIOA = 0x0C, 0x12


class HackpadScanner(Scanner):
    def __init__(self, i2c):
        self.i2c = i2c
        self.ready = False
        self.buf = bytearray(2)

        self.s15 = digitalio.DigitalInOut(board.D6)
        self.s15.switch_to_input(pull=digitalio.Pull.UP)
        self.knob = digitalio.DigitalInOut(board.D9)
        self.knob.switch_to_input(pull=digitalio.Pull.UP)
        self.knob_low = digitalio.DigitalInOut(board.D10)
        self.knob_low.switch_to_output(value=False)

        self.state = 0      # reported to KMK
        self.raw = 0        # last reading
        self.since = ticks_ms()

    @property
    def key_count(self):
        return 16

    def _read_expander(self):
        while not self.i2c.try_lock():
            pass
        try:
            if not self.ready:
                self.i2c.writeto(ADDR, bytes((GPPUA, 0xFF, 0xFF)))  # pull-ups
                self.ready = True
            self.i2c.writeto_then_readfrom(ADDR, bytes((GPIOA,)), self.buf)
        except OSError:
            self.ready = False
            self.buf[0] = self.buf[1] = 0xFF  # treat as released
        finally:
            self.i2c.unlock()
        # pressed = low. GPA0-6 are s1-s7, GPB0-6 are s8-s14
        return (~self.buf[0] & 0x7F) | ((~self.buf[1] & 0x7F) << 7)

    def scan_for_changes(self):
        now = self._read_expander()
        if not self.s15.value:
            now |= 1 << 14
        if not self.knob.value:
            now |= 1 << 15

        t = ticks_ms()
        if now != self.raw:
            self.raw = now
            self.since = t
        if (t - self.since) & 0x1FFFFFFF < 5:  # debounce, 5 ms
            return

        changed = now ^ self.state
        for n in range(16):
            bit = 1 << n
            if changed & bit:
                self.state ^= bit
                pressed = bool(now & bit)
                if pressed:
                    print('knob push' if n == 15 else 's%d' % (n + 1))
                return keypad.Event(n + self.offset, pressed)
