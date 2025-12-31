import os
import sys
import time

# =====================
# INTERNAL STATE
# =====================
GRID = []
GRID_WIDTH = 0
GRID_HEIGHT = 0
FILLER = " "
WRAP_MAP = False

PLAYERS = {}
KEY_BINDS = {}

# =====================
# PLAYER
# =====================
class Player:
    def __init__(self, char, x, y):
        if len(char) != 1:
            raise ValueError("Player character must be exactly 1 character")

        self.char = char
        self.x = x
        self.y = y

# =====================
# KEYS
# =====================
class Keys:
    # Arrow keys (Windows)
    UP    = b"\xe0H"
    DOWN  = b"\xe0P"
    LEFT  = b"\xe0K"
    RIGHT = b"\xe0M"

    # Letters
    A=b"a"; B=b"b"; C=b"c"; D=b"d"; E=b"e"
    F=b"f"; G=b"g"; H=b"h"; I=b"i"; J=b"j"
    K=b"k"; L=b"l"; M=b"m"; N=b"n"; O=b"o"
    P=b"p"; Q=b"q"; R=b"r"; S=b"s"; T=b"t"
    U=b"u"; V=b"v"; W=b"w"; X=b"x"; Y=b"y"; Z=b"z"

    # Numbers
    ZERO=b"0"; ONE=b"1"; TWO=b"2"; THREE=b"3"; FOUR=b"4"
    FIVE=b"5"; SIX=b"6"; SEVEN=b"7"; EIGHT=b"8"; NINE=b"9"

# =====================
# GRID SETUP
# =====================
def initiate(height, width, fillerBlock=" "):
    global GRID, GRID_HEIGHT, GRID_WIDTH, FILLER

    GRID_HEIGHT = height
    GRID_WIDTH = width
    FILLER = fillerBlock

    GRID = [
        [FILLER for _ in range(GRID_WIDTH)]
        for _ in range(GRID_HEIGHT)
    ]

    frame()

# =====================
# PLAYER CONTROL
# =====================
def summon(char, x, y):
    player = Player(char, x, y)
    PLAYERS[id(player)] = player
    frame()
    return player

def allowMapResetting(value: bool):
    global WRAP_MAP
    WRAP_MAP = value

# =====================
# MOVEMENT
# =====================
class Movement:
    @staticmethod
    def UP(player):
        def action():
            player.y -= 1
            if WRAP_MAP:
                player.y %= GRID_HEIGHT
            frame()
        return action

    @staticmethod
    def DOWN(player):
        def action():
            player.y += 1
            if WRAP_MAP:
                player.y %= GRID_HEIGHT
            frame()
        return action

    @staticmethod
    def LEFT(player):
        def action():
            player.x -= 1
            if WRAP_MAP:
                player.x %= GRID_WIDTH
            frame()
        return action

    @staticmethod
    def RIGHT(player):
        def action():
            player.x += 1
            if WRAP_MAP:
                player.x %= GRID_WIDTH
            frame()
        return action

# =====================
# INPUT
# =====================
def keypress(key, func):
    KEY_BINDS[key] = func

def listen():
    if os.name == "nt":
        import msvcrt
        key = msvcrt.getch()
        if key in (b"\x00", b"\xe0"):
            key += msvcrt.getch()
    else:
        key = sys.stdin.read(1).encode()

    if key in KEY_BINDS:
        KEY_BINDS[key]()

# =====================
# RENDER
# =====================
def frame():
    os.system("cls" if os.name == "nt" else "clear")

    grid = [
        [FILLER for _ in range(GRID_WIDTH)]
        for _ in range(GRID_HEIGHT)
    ]

    for p in PLAYERS.values():
        if 0 <= p.x < GRID_WIDTH and 0 <= p.y < GRID_HEIGHT:
            grid[p.y][p.x] = p.char

    for row in grid:
        print("".join(row))

# =====================
# GAME LOOP
# =====================
def run():
    while True:
        listen()
        time.sleep(0.01)
