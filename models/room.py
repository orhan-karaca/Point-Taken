from ursina import Entity, color, scene
from ursina.shaders import unlit_shader

from . import audience_model, bench_model, moderator_model, player_model

WOOD = "#754337"
OAK = "#dc9960"
TEAL = "#235354"
GOLD = "#f5bf65"


# --- ROOM PIECES.
def block(paint, position, size, parent=scene):
    return Entity(model="cube", color=color.hex(paint), position=position,
                  scale=size, shader=unlit_shader, parent=parent)


# --- FLOOR AND WALL.
# offset every other row so the floorboards don’t line up.
def hall():
    for row in range(21):
        for column in range(-4, 5):
            x = column * 3 + (row % 2) * 1.5
            paint = ("#d69265", "#e4a372", "#dda06c")[(row + column) % 3]
            block(paint, (x, -.06, 5 - row * .7), (3, .12, .7))
    block("#a6d3c7", (0, 4, 5.5), (24, 8, .2))
    block(WOOD, (0, .72, 5.3), (24, 1.44, .2))
    for x in range(-11, 12):
        block("#995846", (x, .72, 5.18), (.9, 1.18, .05))
    block(OAK, (0, 1.45, 5.2), (24, .12, .45))

    # --- WINDOWS.
    for x in (-9, -6, -3, 3, 6, 9):
        block(TEAL, (x, 3.55, 5.25), (2.14, 3.5, .2))
        block("#c2e8f1", (x, 3.55, 5.12), (1.94, 3.3, .08))
        block("#fff3d4", (x, 3.55, 5), (.07, 3.3, .1))
        block("#fff3d4", (x, 3.55, 5), (1.94, .07, .1))
        block(OAK, (x, 1.82, 5), (2.35, .12, .55))

    # --- SCHOOL CLOCK.
    for paint, size, z in ((TEAL, 1.05, 5.2), ("#fff1ce", .9, 5.1)):
        Entity(model="sphere", color=color.hex(paint), position=(0, 3.15, z),
               scale=(size, size, .12), shader=unlit_shader)
    block(WOOD, (-.09, 3.22, 5), (.055, .27, .04)).rotation_z = -52
    block(WOOD, (.14, 3.25, 5), (.045, .37, .04)).rotation_z = 55


# --- AUDIENCE.
# leave an aisle between the two benches in each row.
def audience():
    colours = ("#222e4e", "#7a392b", "#462d36", "#c66035", "#976345", "#352a40")
    skins = ("#f7bd91", "#ae6544", "#df9363")
    styles = ((0, 3, 1, 2), (2, 0, 3, 1), (3, 1, 2, 0))
    for row in range(3):
        for side in (-1, 1):
            bench = Entity(position=(side*3.35, 0, -3.05 - row*1.74))
            bench_model.build(bench)
            for seat, x in enumerate((-1.95, -.65, .65, 1.95)):
                student = Entity(parent=bench, position=(x, .44, 0), rotation_y=-side*9)
                style = styles[row][seat if side == -1 else 3-seat]
                hair = colours[(seat*5 + row*2 + side) % len(colours)]
                skin = skins[(seat + row + side) % len(skins)]
                audience_model.build(student, style, hair, skin)


# --- DESKS.
def desk(x, y, z, angle, width):
    table = Entity(position=(x, y, z), rotation_y=angle)
    block(WOOD, (0, .51, 0), (width, 1.02, .78), table)
    block(TEAL, (0, .54, -.4), (width-.22, .71, .03), table)
    block(GOLD, (0, .54, -.43), (.22, .22, .03), table).rotation_z = 45
    block("#512f32", (0, .08, 0), (width+.12, .16, .88), table)
    block(OAK, (0, 1.06, 0), (width+.24, .12, 1), table)
    block(TEAL, (0, 1.14, 0), (.9, .04, .62), table)
    for side in (-1, 1):
        block("#fff0cb", (side*.21, 1.17, 0), (.39, .025, .55), table)


# --- SPEAKERS.
# the menu needs the rival’s position to swap students.
def build(opponent):
    hall()
    audience()
    block(WOOD, (0, .105, 3.44), (3.6, .21, 1.12))
    desk(0, 0, 2.48, 0, 4)
    moderator_model.build(Entity(position=(0, .21, 3.45), rotation_y=-9))
    for side in (-1, 1):
        desk(side*1.85, 0, -.32, 0, 1.32)
    player_model.build(Entity(x=3.54, rotation_y=21))
    rival = Entity(x=-3.54, rotation_y=-39)
    opponent.build(rival)
    return rival
