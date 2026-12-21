from .parts import fringe, oval, uniform


# --- PLAYER.
def build(parent):
    head = uniform(parent, skin="#ffcca1", coat="#10433a", tie="#c3333c",
                   iris="#965230", glasses=True)

    # --- NAVY FRINGE AND TUFT.
    # the player’s hair parts on the opposite side from macy’s.
    fringe(head, "#223259", part=-1, bang="#324575")
    oval(head, "#223259", (0.05, 0.72, 0), (0.46, 0.11, 0.17), tilt=-13)
