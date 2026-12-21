from .parts import oval, uniform


# --- CHASE. inspired by draco malfoy
# the serious setting changes the eyebrows and mouth.
def build(parent):
    head = uniform(parent, skin='#ffdab6', coat='#223052',
                   tie='#982441', iris='#3979ad', serious=True)

    # --- BACK AND SIDES.
    blond, cream = '#d3bd98', '#fff0ca'
    oval(head, blond, (0, .09, .12), (1.34, 1.19, 1.18))
    oval(head, cream, (0, .36, .02), (1.32, .80, 1.19))
    for side in (-1, 1):
        oval(head, blond, (side * .565, .22, -.19), (.22, .59, .43), -side * 14)

    # --- SWEPT FRINGE.
    oval(head, blond, (-.22, .43, -.39), (.96, .38, .45), -22)
    oval(head, cream, (-.24, .56, -.34), (1.02, .42, .51), -20)
    oval(head, cream, (.40, .43, -.32), (.62, .34, .43), 38)
    oval(head, blond, (.075, .39, -.55), (.16, .44, .17), 30)
