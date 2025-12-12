from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.handlers.sequences import simple_key_sequence

from kmk.extensions.display import Display
from kmk.extensions.display.ssd1306 import SSD1306
from kmk.extensions.display.renderer import Renderer

import board


#   OLED RENDERER (shows tractor info and key labels)
class TractorRenderer(Renderer):
    # Your bitmap as a 2D list
    TRACTOR_BITMAP = 
    [
    [0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0],
    [0,0,0,0,0,1,1,1,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,1,1,1,0,0,0,0,0],
    [0,0,0,1,1,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,1,1,1,0,0,0],
    [0,0,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,1,0,0,0],
    [0,0,1,0,1,1,1,1,1,1,1,0,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,0,0],
    [0,0,1,0,1,1,1,1,1,1,1,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,0,0],
    [0,0,1,0,1,1,1,1,1,1,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,0,0],
    [0,1,0,1,1,1,1,1,1,0,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,0,0],
    [0,1,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,0],
    [0,1,0,1,1,1,1,1,1,1,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,0],
    [0,1,0,1,1,1,1,1,1,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,0],
    [0,1,0,1,1,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,0],
    [0,1,0,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,0,1,1,1,1,1,1,1,0,1,0],
    [0,1,0,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0,1,1,1,1,1,1,0,1,0],
    [0,1,0,1,1,1,1,1,1,1,1,0,0,0,0,1,1,1,1,1,1,1,0,1,1,1,1,1,1,0,1,0],
    [0,1,0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,0,1,0],
    [0,1,0,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,1,0],
    [0,1,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,1,0],
    [0,1,0,1,1,1,1,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,0,1,0],
    [0,1,0,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,1,1,1,1,1,0,1,0],
    [0,1,0,1,1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,0,1,0],
    [0,1,0,1,1,1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,0,1,1,0],
    [0,1,1,0,1,1,1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,1,0,1,0,0],
    [0,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,0,0],
    [0,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,1,0,0],
    [0,0,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,0,0,0],
    [0,0,0,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,0,0,0],
    [0,0,0,0,1,1,1,0,0,0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,0,0,0,0],
    [0,0,0,0,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    ]

    def render(self, display):
        display.fill(0)

        # Top title
        display.text("TRACTOR MODE", 0, 0, 1)

        # Key labels (short reference)
        display.text("E Q V C ENG CAM", 0, 12, 1)

        # Draw bitmap
        for y, row in enumerate(self.TRACTOR_BITMAP):
            for x, pixel in enumerate(row):
                if pixel:
                    display.pixel(x, y+24, 1)  # +24 to leave space for text

        display.show()


#   KEYBOARD SETUP
keyboard = KMKKeyboard()

keyboard.col_pins = (
    board.A1,   # col0 = Analog1
    board.A0,   # col1 = Analog0
    board.MISO  # col2 = MISO
)

keyboard.row_pins = (
    board.A2,   # row0 = Analog2
    board.A3    # row1 = Analog3
)

keyboard.diode_orientation = keyboard.DIODE_COL2ROW


#   MACROS / KEYMAP
ENTER_EXIT = KC.E
ATTACH = KC.Q
LOWER_TOOL = KC.V
CRUISE = KC.C
ENGINE = KC.ENTER
CAMERA = KC.CAPS

keyboard.keymap = [
    [
        ENTER_EXIT,   # Row0 Col0
        ATTACH,       # Row0 Col1
        LOWER_TOOL,   # Row0 Col2

        CRUISE,       # Row1 Col0
        ENGINE,       # Row1 Col1
        CAMERA,       # Row1 Col2
    ]
]


#   OLED SETUP
display = Display(
    drivers=[
        SSD1306(
            i2c=board.I2C(),
            width=128,
            height=32,
            addr=0x3C
        )
    ],
    renderer=TractorRenderer(),
)

keyboard.extensions.append(display)

#   RUN
keyboard.go()
