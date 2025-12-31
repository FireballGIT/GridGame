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