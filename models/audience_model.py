from ursina import Entity

from .parts import GOLD, WHITE, oval


# --- SEATED STUDENTS.
# the camera only sees the students from behind.
def build(parent, style, hair, skin):
    oval(parent, "#10433a", (0, .23, 0), (.54, .55, .43))
    for side in (-1, 1):
        oval(parent, "#155246", (side*.226, .22, .015), (.18, .41, .24), side*12)
        oval(parent, WHITE, (side*.091, .445, -.135), (.236, .092, .165), -side*17)
    oval(parent, skin, (0, .46, 0), (.21, .155, .22))

    # --- HEAD AND HAIR.
    head = Entity(parent=parent, y=.86)
    light = "#" + "".join(f"{min(255, channel + 17):02x}" for channel in bytes.fromhex(hair.lstrip("#")))
    oval(head, skin, (0, 0, .027), (.722, .699, .69))
    for side in (-1, 1):
        oval(head, skin, (side*.35, -.058, 0), (.10, .135, .10))
    oval(head, hair, (0, .05, -.046), (.756, .71, .704))

    if style == 0:
        # --- RIBBON AND BOB.
        oval(head, hair, (0, -.143, -.045), (.80, .451, .675))
        oval(head, light, (-.075, .2715, -.092), (.431, .295, .49), -22)
        for side in (-1, 1):
            oval(head, "#d93146", (side*.095, .053, -.409), (.18, .137, .104), side*24)
            oval(head, "#a8253e", (side*.055, -.047, -.409), (.076, .179, .062), side*25)
        oval(head, GOLD, (0, .049, -.46), (.087, .087, .054))

    elif style == 1:
        # --- DOUBLE BUNS.
        for side in (-1, 1):
            oval(head, GOLD, (side*.246, .213, -.206), (.189, .045, .124), side*43)
            oval(head, hair, (side*.265, .295, -.082), (.27, .27, .277))
            oval(head, light, (side*.291, .35, -.172), (.107, .049, .081), side*35)

    elif style == 2:
        # --- BRAIDS.
        oval(head, light, (.081, .3033, -.065), (.381, .24, .406), 16)
        for side in (-1, 1):
            for i in range(4):
                x = side * (.263 + .017*(-1)**i)
                oval(head, light if i % 2 else hair, (x, -.19-.081*i, -.215),
                     (.138, .154, .14), side*28*(-1)**i)
            oval(head, GOLD, (side*.248, -.51, -.216), (.109, .056, .109))
            oval(head, hair, (side*.255, -.568, -.216), (.103, .115, .099))

    else:
        # --- SHORT CURLS.
        for i, height in enumerate((.17, .285, .31, .285, .17)):
            oval(head, hair, ((i-2)*.14, height, -.083), (.24, .24, .332))
        for i, height in enumerate((.108, .199, .145, .101)):
            oval(head, light if i % 2 else hair, ((i-1.5)*.135, height, -.299), (.218, .228, .216))
