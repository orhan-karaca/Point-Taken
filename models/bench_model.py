from ursina import Entity, color
from ursina.shaders import unlit_shader


# --- AUDIENCE BENCH.
# the red panels face the camera.
def build(parent):
    def piece(paint, position, size, model="cube"):
        Entity(parent=parent, model=model, position=position, scale=size,
               color=color.hex(paint), shader=unlit_shader)

    wood = "#512f32"
    for x in (-2.47, 2.47):
        for z in (-.26, .26):
            piece(wood, (x, .16, z), (.16, .32, .15))

    piece(wood, (0, .32, 0), (5.25, .10, .72))
    piece("#ae3943", (0, .405, 0), (5.16, .07, .72))
    piece("#754337", (0, .60, -.37), (5.21, .50, .12))
    piece(wood, (0, .84, -.37), (5.25, .06, .17))
    piece("#dc9960", (0, .89, -.37), (5.25, .04, .18))

    for x in (-1.95, -.65, .65, 1.95):
        piece("#7a2436", (x, .59, -.44), (1.23, .38, .04))
        piece("#af3545", (x, .59, -.47), (1.16, .31, .05))
        piece("#f5bf65", (x, .59, -.50), (.075, .075, .04), "sphere")
