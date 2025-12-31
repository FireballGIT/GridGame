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
import gridgame as g

g.initiate(8, 8)
p = g.summon("P", 0, 0)
g.allowMapResetting(True)
g.keypress("UP", g.Movement.UP(p))
g.keypress("DOWN", g.Movement.DOWN(p))
g.keypress("LEFT", g.Movement.LEFT(p))
g.keypress("RIGHT", g.Movement.RIGHT(p))

g.frame()

while True:
    g.listen()
```

## Installation

```bash
pip install GridGame
