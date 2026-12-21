from PIL import Image, ImageDraw
from ursina import Entity, Texture, camera, mouse, window

from gameplay.debate import DEBATES
from gameplay.fallacies import FALLACIES
from gameplay.progress import ORDER, unlocked
from panel.panel import Panel, paper
from panel.transcript import PORTRAITS, font, wrap_words


# --- HOW TO PLAY.
FAQ = [
    ("What is Point Taken?",
     "Spot logical fallacies in your opponent’s arguments and make sound arguments of your own. A fallacy is a mistake in reasoning."),
    ("When should I object?",
     "If you hear a fallacy, click Objection! and type its name. If the reasoning holds up, choose Let it stand, even if you disagree."),
    ("How do I make a sound argument?",
     "Choose the reply that answers the question and gives a good reason for your position."),
    ("How do the three lifelines work?",
     "Drag the gold handle left and release. Each lifeline works once per debate.\n"
     "50/50 removes two wrong replies.\n"
     "Slow time halves the clock speed while you decide whether to object.\n"
     "Hint pauses the game and gives you a clue. Click × to resume."),
    ("How does crowd favor work?",
     "You start at zero. Green shows your lead and red shows your opponent’s lead. Each round gives you two chances to change the score."),
    ("How are objections scored?",
     "Name the fallacy correctly to gain 1 point. A wrong objection, a missed fallacy or a timeout costs 1 point. Letting a sound argument stand earns 0."),
    ("How are replies scored?",
     "Choose the strongest of four replies to gain 1 point. Any other reply costs 1 point."),
    ("How does the debate end?",
     "Reach +5 to win immediately. At −5, you lose immediately. Otherwise, after the fifth round, you win above zero, lose below zero and draw at zero."),
]


# --- MAIN MENU.
class Menu(Entity):
    def __init__(self, change_rival):
        # anchor the menu to the right edge so it stays in place when the camera moves.
        super().__init__(parent=camera.ui, model="quad", origin=(.5, 0),
                         x=window.right.x, scale=(725/1440, 1))
        self.change_rival = change_rival
        self.panel = None
        self.sheet = paper()
        self.show_menu()

    # check for new unlocks when the player returns.
    def show_menu(self):
        self.enabled = True
        self.available = unlocked()
        self.page = None
        self.hover = None

        # shift the view so the menu leaves room for the debaters.
        camera.orthographic_lens.setFilmOffset(725/1440 * camera.fov * .35, 0)
        self.draw()

    # --- DRAWING THE MENU.
    # start with a clean background and rebuild the list of clickable buttons for this page.
    def draw(self):
        image = self.sheet.copy()
        draw = ImageDraw.Draw(image)
        self.buttons = {}
        cream, gold = "#fff4dc", "#ffca70"
        heading = font("segoeuib.ttf", 36)
        body = font("segoeui.ttf", 30)

        # --- MENU BUTTONS.
        # draw locked debates in grey and leave them out of the clickable buttons.
        def button(key, box, label):
            locked = key in DEBATES and key not in self.available
            if not locked:
                self.buttons[key] = box
            x, y, right, bottom = box
            active = self.hover == key
            if locked:
                draw.rounded_rectangle(box, 22, "#343436", "#58585a", 3)
            else:
                draw.rounded_rectangle(box, 22, "#574153" if active else "#392e39",
                                       gold if active else "#755e65", 3)

            # show the topic beside the portrait. for locked debates, show who to beat first.
            if key in DEBATES:
                with Image.open(PORTRAITS / key.lower() / "smile.png") as portrait:
                    icon = portrait.convert("RGBA").resize((142, 142), Image.Resampling.LANCZOS)
                    if locked:
                        icon = icon.convert("LA").convert("RGBA")
                    image.paste(icon, (x + 18, y + 38), icon)
                if locked:
                    previous = ORDER[ORDER.index(key)-1]
                    draw.text((x + 178, y + 52), label, "#cdcdcf", heading)
                    draw.text((x + 178, y + 115), f"Beat {previous} to unlock", "#bababd", body)
                    return
                draw.text((x + 178, y + 23), label, gold, heading)
                for i, line in enumerate(wrap_words(DEBATES[key].MOTION, body, 435)):
                    draw.text((x + 178, y + 82 + i*37), line, cream, body)
            else:
                draw.text(((x+right)/2, (y+bottom)/2), label, cream, heading, anchor="mm")

        # --- DEBATE SELECTION.
        # a page of none means the player is on the main menu. list the opponents in debate order.
        if self.page is None:
            draw.text((46, 123), "Point Taken", cream, font("segoeuib.ttf", 82))
            draw.text((50, 249), "Choose a debate", gold, heading)
            for i, name in enumerate(ORDER):
                y = 340 + 250*i
                button(name, (46, y, 679, y+220), f"{i+1}   {name}")
            button("library", (46, 1120, 679, 1230), "Fallacy library")
            button("faq", (46, 1255, 679, 1365), "FAQ")
        else:
            # --- LIBRARY AND FAQ.
            # the faq and library both show four entries per page.
            title = "FAQ" if self.guide is FAQ else "Fallacy library"
            draw.text((46, 64), title, cream, font("segoeuib.ttf", 56))

            # count the last page even if it has fewer than four entries.
            start = self.page * 4
            pages = (len(self.guide) + 3) // 4
            if pages > 1:
                draw.text((675, 90), f"{self.page+1} / {pages}", gold, body, anchor="ra")
            y = 175
            for name, definition in self.guide[start:start+4]:
                for line in wrap_words(name, heading, 630):
                    draw.text((46, y), line, gold, heading)
                    y += 48
                for paragraph in definition.splitlines():
                    for line in wrap_words(paragraph, body, 630):
                        draw.text((46, y), line, cream, body)
                        y += 39
                y += 45

            # always show back. only show the page buttons when there is somewhere to go.
            button("back", (46, 1280, 211, 1370), "Back")
            if self.page:
                button("prev", (230, 1280, 475, 1370), "Previous")
            if self.page + 1 < pages:
                button("next", (494, 1280, 679, 1370), "Next")
        self.texture = Texture(image, filtering="nearest")

    # --- MOUSE CONTROLS.
    def pointed_button(self):
        # measure the mouse position from the top left of the menu to check which button it touches.
        x = 725 + (mouse.x - self.x) * 1440
        y = (.5 - mouse.y) * 1440
        for key, (left, top, right, bottom) in self.buttons.items():
            if left <= x <= right and top <= y <= bottom:
                return key

    # only redraw the hover effect when the mouse enters or leaves a button.
    def update(self):
        key = self.pointed_button()
        if key != self.hover:
            self.hover = key
            self.draw()

    # --- MENU CLICKS.
    # ignore keyboard input and other mouse buttons.
    def input(self, key):
        if key != "left mouse down":
            return
        choice = self.pointed_button()

        # switch opponents and hide the menu. reuse the debate panel after the first game.
        if choice in DEBATES:
            self.change_rival(choice)
            self.enabled = False
            if self.panel:
                self.panel.start(choice)
            else:
                self.panel = Panel(choice, self)
            return

        # both guides start on page zero and share the same navigation buttons.
        if choice in ("library", "faq"):
            self.guide = FAQ if choice == "faq" else FALLACIES
            self.page = 0
        elif choice == "back":
            self.page = None
        elif choice in ("prev", "next"):
            self.page += 1 if choice == "next" else -1
        else:
            return
        self.hover = None
        self.draw()
