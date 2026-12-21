from math import cos, sin, tau

from .parts import oval, uniform


# --- THEO. inspired by miles morales
def build(parent):
    head = uniform(parent, skin="#b76b48", coat="#10433a", tie="#ffba42", iris="#cf7a28")

    # --- BACK AND SIDES.
    oval(head, "#241c2e", (0, .12, .10), (1.34, 1.22, 1.18))
    for side in (-1, 1):
        oval(head, "#241c2e", (side * .54, .20, -.14), (.24, .49, .43), tilt=-side * 9)

    # --- CURLS.
    # the bottom row has ten curls and the top row has six.
    colors = ("#322235", "#422c3e", "#392438")
    for count, radius, height, size in ((10, .49, .44, .46), (6, .26, .63, .52)):
        for i in range(count):
            angle = tau * i / count + height
            x = radius * cos(angle) - .03
            y = height + .035 * sin(3 * angle)
            z = radius * sin(angle)
            oval(head, colors[i % 3], (x, y, z), (size, size, size))

    # --- FRONT CURL.
    oval(head, "#3c2638", (-.07, .35, -.55), (.32, .31, .30))
