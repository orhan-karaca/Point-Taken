from .parts import oval, uniform, fringe


# --- MACY.
def build(parent):
    head = uniform(parent, skin='#ffcca1', coat='#10433a',
                   tie='#c83339', iris='#158374', bow_tie=True)

    # --- FRINGE AND BUN.
    # the bun needs to clear the fringe when viewed from the front.
    fringe(head, '#c73926', part=1, bang='#e24b2f')
    oval(head, '#af3026', (-.49, .55, .18), (.55, .55, .56))

    # --- HAIR RIBBON.
    oval(head, '#ee3348', (-.62, .49, -.22), (.23, .19, .20), tilt=-22)
    oval(head, '#ee3348', (-.45, .56, -.37), (.23, .19, .20), tilt=-22)
    oval(head, '#ffd46d', (-.54, .53, -.51), (.11, .11, .11))

    # --- EARRINGS.
    for side in (-1, 1):
        oval(head, '#ffd46d', (side * .67, -.17, -.11), (.08, .09, .08))
