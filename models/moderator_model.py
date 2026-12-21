from .parts import fringe, oval, uniform


# --- MODERATOR.
def build(parent):
    head = uniform(parent, skin="#ffcca1", coat="#424254", tie="#388078",
                   iris="#7b5131", glasses=True)

    # --- SILVER HAIR AND SIDEBURNS.
    # the darker sideburns stand out next to the glasses.
    fringe(head, "#c4c1cf", part=1, bang="#e3e0ed")
    for side in (-1, 1):
        oval(head, "#a59fb6", (side * .57, .08, -.23), (.15, .36, .2))
