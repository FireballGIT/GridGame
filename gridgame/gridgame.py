# GridGame.py
from enum import Enum

# ---------- Keys ----------
class Keys(Enum):
    UP = "up"
    DOWN = "down"
    LEFT = "left"
    RIGHT = "right"
    A = "a"
    S = "s"
    # add more if needed

# ---------- Player ----------
class Player:
    def __init__(self, char, x=0, y=0):
        self.char = char
        self.x = x
        self.y = y

# ---------- Movement ----------
class Movement:
    @staticmethod
    def UP(player, game):
        player.y -= 1
        if game.wrap_map:
            player.y %= game.height
        else:
            player.y = max(0, player.y)
        game.frame()

    @staticmethod
    def DOWN(player, game):
        player.y += 1
        if game.wrap_map:
            player.y %= game.height
        else:
            player.y = min(game.height-1, player.y)
        game.frame()

    @staticmethod
    def LEFT(player, game):
        player.x -= 1
        if game.wrap_map:
            player.x %= game.width
        else:
            player.x = max(0, player.x)
        game.frame()

    @staticmethod
    def RIGHT(player, game):
        player.x += 1
        if game.wrap_map:
            player.x %= game.width
        else:
            player.x = min(game.width-1, player.x)
        game.frame()

# ---------- GridGame ----------
class GridGame:
    def __init__(self):
        self.width = 5
        self.height = 5
        self.players = []
        self.wrap_map = False
        self.keybinds = {}
        self.filler = " "  # default filler

    # Initialize grid
    def initiate(self, height, width, fillerBlock=None):
        self.width = width
        self.height = height
        self.players = []
        self.filler = fillerBlock if fillerBlock is not None else " "

    # Summon a player
    def summon(self, char, x=0, y=0):
        player = Player(char, x, y)
        self.players.append(player)
        return player

    # Set wrap-around
    def allowMapResetting(self, boolean=True):
        self.wrap_map = boolean

    # Key binding decorator
    def keypress(self, key):
        def decorator(func):
            self.keybinds[key] = func
            return func
        return decorator

    # Trigger a key action
    def trigger_key(self, key):
        if key in self.keybinds:
            self.keybinds[key]()
        else:
            print(f"No function bound to {key}")

    # Display grid
    def display_grid(self):
        print("=" * (self.width * 2 + 1))
        for y in range(self.height):
            row = "|"
            for x in range(self.width):
                p_here = [p for p in self.players if p.x == x and p.y == y]
                row += (p_here[0].char if p_here else self.filler) + "|"
            print(row)
        print("=" * (self.width * 2 + 1))

    # Redraw grid (clears terminal)
    def frame(self):
        print("\033[H\033[J", end="")  # clear screen
        self.display_grid()
