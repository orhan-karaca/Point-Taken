from PIL import Image, ImageDraw
from ursina import Entity, Texture

from dialogue import hints
from .transcript import font, wrap_words


# --- PLAYER AIDS.
LABELS = {"half": "50/50", "slow": "Slow time", "hint": "Hint"}


class Aids(Entity):
    def __init__(self, panel):
        super().__init__(parent=panel, x=-1-112/725, y=.5-1250/1440,
                         model="quad", scale=(188/725, 320/1440), enabled=False)
        self.card = Entity(parent=panel, x=-1-285/725, y=.5-565/1440,
                           model="quad", scale=(530/725, 330/1440), enabled=False)
        self.dragging = None
        self.distance = 0

    def show(self, game):
        self.enabled = game.phase in ("listen", "type", "reply")
        if not self.enabled:
            return
        image = Image.new("RGBA", (188, 320))
        draw = ImageDraw.Draw(image)
        for i, (key, label) in enumerate(LABELS.items()):
            top = i * 112
            ink = "#ffcf75" if game.can_use(key) else "#b4a9af"
            if key == "slow" and game.slow:
                label, ink = "½ speed", "#73e5bd"
            elif key in game.used:
                label += " ✓"
            draw.rounded_rectangle((0, top, 187, top+95), 18, "#30232d", ink, 3)
            available = game.can_use(key)
            draw.text((94, top + (25 if available else 47)), label, ink, font("segoeuib.ttf", 27), anchor="mm")
            if available:
                y = top + 66
                x = 156 - (self.distance if self.dragging == key else 0)
                draw.rounded_rectangle((14, y-17, 174, y+17), 17, "#19131b")
                draw.line((x, y, 156, y), ink, 5)
                draw.ellipse((x-18, y-18, x+18, y+18), ink)
                draw.line([(x+4, y-8), (x-5, y), (x+4, y+8)], "#30232d", 4)
        self.texture = Texture(image)

    # --- SLIDE LEFT.
    # a short drag won’t use up a lifeline.
    def grab(self, game, x, y):
        if not self.enabled or abs(x + 50) > 24:
            return
        for i, key in enumerate(LABELS):
            if game.can_use(key) and abs(y - (1156 + 112*i)) <= 24:
                self.dragging = key
                self.start_x = x
                self.start_y = y
                return

    def slide(self, game, x, y):
        distance = max(0, min(124, self.start_x - x))
        if abs(y - self.start_y) > 50:
            distance = 0
        if distance != self.distance:
            self.distance = distance
            self.show(game)

    def reset_slider(self):
        self.dragging = None
        self.distance = 0

    # --- HINT CARD.
    # the timer stops until the player closes the hint.
    def hint(self, game):
        image = Image.new("RGBA", (530, 330))
        draw = ImageDraw.Draw(image)
        draw.rounded_rectangle((0, 0, 529, 329), 22, "#30232d", "#ffcf75", 3)
        draw.text((32, 24), "Hint", "#ffcf75", font("segoeuib.ttf", 38))
        draw.text((484, 45), "×", "#fff4dc", font("segoeuib.ttf", 42), anchor="mm")
        body = font("segoeui.ttf", 33)
        for i, line in enumerate(wrap_words(hints.text(game), body, 465)):
            draw.text((32, 94 + 45*i), line, "#fff4dc", body)
        self.card.texture = Texture(image)
        self.card.enabled = True
