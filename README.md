# GridGame

GridGame is a simple text-based **grid game engine** in Python.  
It allows you to create custom grids, summon players, handle movement, and optionally wrap around the map edges. Perfect for prototyping grid-based games or building small text-based adventures.

## Features

- Custom grid size and filler block
- Summon multiple players
- Movement with optional wrap-around
- Key bindings using decorators
- Auto-updating grid display

## Usage

```python
import GridGame as g

game = g.GridGame()
game.initiate(6, 8, fillerBlock=".")  # 6x8 grid with dots
game.allowMapResetting(True)

player1 = game.summon("P", 2, 2)

@g.keypress(g.Keys.UP)
def move_up():
    g.Movement.UP(player1, game)

@g.keypress(g.Keys.DOWN)
def move_down():
    g.Movement.DOWN(player1, game)

# Show initial grid
game.frame()

# Simple input loop
while True:
    k = input("Press key (up/down/left/right, q to quit): ").lower()
    if k == "q":
        break
    for key in g.Keys:
        if k.value == k:
            game.trigger_key(key)
            break
```

## Installation

```bash
pip install GridGame
