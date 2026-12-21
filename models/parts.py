from ursina import Circle, Entity, Vec3, color
from ursina.shaders import unlit_shader

INK = "#211d34"
GOLD = "#f4bd5b"
WHITE = "#fff9eb"


# --- BASIC SHAPES.
# size gives the full width, height and depth. tilt is in degrees.
def oval(parent, paint, position, size, tilt=0):
    return Entity(parent=parent, model="sphere", position=position, scale=size,
                  color=color.hex(paint), rotation_z=tilt, shader=unlit_shader)


def segment(parent, paint, start, end, width):
    # overlap the ends so the joints don’t leave gaps.
    a, b = Vec3(*start), Vec3(*end)
    piece = oval(parent, paint, (a+b)/2, (width, width, (b-a).length()+width*.7))
    piece.lookAt(parent, b)


# --- HAIR.
# switch the part from 1 to -1 to flip the fringe.
def fringe(head, hair, part, bang):
    oval(head, hair, (0, .08, .12), (1.35, 1.22, 1.22))
    oval(head, hair, (0, .385, .02), (1.33, .69, 1.19))

    oval(head, bang, (-part*.215, .431, -.39), (1.01, .421, .506), -part*29)
    oval(head, bang, (part*.41, .376, -.34), (.666, .395, .455), part*41)
    for side in (-1, 1):
        oval(head, hair, (side*.57, .20, -.18), (.19, .51, .46), -side*12)


# --- HEAD AND FACE.
# changing the sign of x puts the same feature on the other side.
def face(head, skin, iris, glasses, serious):
    oval(head, skin, (0, 0, 0), (1.3, 1.24, 1.18))
    for side in (-1, 1):
        x = side * .247

        # --- EARS AND CHEEKS.
        oval(head, skin, (side*.635, -.09, -.04), (.194, .24, .20))
        oval(head, "#e98677", (side*.366, -.18, -.474), (.129, .055, .062))

        # --- EYEBROWS.
        angle = -side * (17 if serious else 6)
        oval(head, INK, (x, .099, -.566), (.18, .042, .046), angle)

        # --- EYES.
        # the white dot goes in front of the pupil.
        oval(head, INK, (x, -.055, -.535), (.167, .218, .085))
        oval(head, iris, (x, -.088, -.571), (.133, .134, .033))
        oval(head, INK, (x, -.038, -.586), (.108, .133, .024))
        oval(head, WHITE, (x-.031, .003, -.602), (.055, .055, .024))

        # --- GLASSES.
        if glasses:
            segment(head, INK, (side*.446, -.035, -.615), (side*.634, -.025, -.05), .029)
            ring = Circle(40, radius=.204, mode="line", thickness=5)
            Entity(parent=head, model=ring, position=(x, -.049, -.615),
                   color=color.hex(INK), shader=unlit_shader)

    # draw the bridge once, after both frames.
    if glasses:
        oval(head, INK, (0, -.026, -.615), (.121, .036, .041))

    # --- MOUTH.
    if serious:
        oval(head, INK, (0, -.218, -.559), (.115, .026, .033))
    else:
        for side in (-1, 1):
            oval(head, INK, (side*.032, -.216, -.56), (.091, .029, .033), -side*17)


# --- BODY AND UNIFORM.
# all five characters use this uniform.
def uniform(parent, skin, coat, tie, iris, glasses=False, bow_tie=False, serious=False):
    # --- LEGS AND SHOES.
    for side in (-1, 1):
        x = side*.151
        oval(parent, "#273047", (x, .348, 0), (.225, .623, .238))
        oval(parent, INK, (x, .099, -.067), (.266, .198, .36))

    # --- HIPS AND HEAD.
    # the head moves with the upper body.
    body = Entity(parent=parent, y=.56)
    head = Entity(parent=body, y=1.16)

    # --- BLAZER, COLLAR AND TIE.
    # the bow tie and regular tie share the same knot.
    oval(body, coat, (0, .271, 0), (.688, .869, .527))
    for side in (-1, 1):
        oval(body, WHITE, (side*.074, .463, -.235), (.116, .287, .06), side*37)
        if bow_tie:
            oval(body, tie, (side*.092, .443, -.282), (.16, .134, .065), side*17)
    if not bow_tie:
        oval(body, tie, (0, .354, -.266), (.093, .211, .054))
    oval(body, tie, (0, .454, -.30), (.115, .105, .059))

    for y in (.162, .063):
        oval(body, GOLD, (0, y, -.253), (.049, .049, .046))

    # --- SLEEVES AND HANDS.
    for side in (-1, 1):
        shoulder = (side*.26, .432, 0)
        hand = (side*.412, .04, -.14)
        segment(body, coat, shoulder, hand, .195)
        oval(body, skin, hand, (.209, .211, .20))

    # the character files need the head to attach hair and accessories.
    face(head, skin, iris, glasses, serious)
    return head
