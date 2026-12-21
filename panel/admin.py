from PIL import Image, ImageDraw
from ursina import Entity, Texture, camera, mouse

from gameplay.debate import DEBATES, TARGET, Debate
from gameplay.progress import record_win
from .transcript import font, opening, wrap_words


# --- ADMIN PANEL.
# f1 pauses the debate and opens the controls.
class Admin(Entity):
    def __init__(self, panel, change_rival):
        super().__init__(parent=camera.ui, model="quad", scale=(1000/1440, 850/1440),
                         z=-.1, enabled=False)
        self.panel = panel
        self.change_rival = change_rival

    def toggle(self):
        self.enabled = not self.enabled
        if not self.enabled:
            for clip, position in self.paused_audio:
                clip.play(position)
            return
        self.paused_audio = []
        for clip in self.panel.sounds.clips.values():
            if clip.playing:
                self.paused_audio.append((clip, clip.time))
                clip.stop(destroy=False)
        game = self.panel.game
        image = Image.new("RGB", (1000, 850), "white")
        draw = ImageDraw.Draw(image)
        draw.rectangle((0, 0, 999, 849), outline="black", width=4)
        face = font("segoeuib.ttf", 27)
        draw.text((40, 28), f"ADMIN     {game.opponent}     Round {game.round_number}     Score {game.score}", "black", face)

        # --- ANSWER KEY.
        answer, why, replies = game.current_round[2:5]
        decision = f"Object — {answer}" if answer else "Let it stand"
        best = next(i for i, reply in enumerate(replies) if not reply[1])
        y = 95
        for text in (decision, why, f"Reply {best + 1} — {replies[best][0]}"):
            for line in wrap_words(text, face, 920):
                draw.text((40, y), line, "black", face)
                y += 35
            y += 10

        # --- TEST BUTTONS.
        # only clicks inside a button count.
        self.actions = {}
        def row(y, labels):
            width = 930 // len(labels)
            for i, label in enumerate(labels):
                x = 40 + i * width
                box = (x, y, x + width - 12, y + 70)
                draw.rectangle(box, outline="black", width=3)
                draw.text((x + width/2 - 6, y + 35), label, "black", face, anchor="mm")
                self.actions[box] = label

        row(460, DEBATES)
        row(550, [f"Round {n}" for n in range(1, 6)])
        row(640, ["Win debate", "Draw debate", "Lose debate"])
        row(730, ["Restart debate", "Close (F1)"])
        self.texture = Texture(image, filtering="nearest")

    def click(self):
        x, y = 500 + mouse.x * 1440, 425 - mouse.y * 1440
        for (left, top, right, bottom), action in self.actions.items():
            if left <= x <= right and top <= y <= bottom:
                if action == "Close (F1)":
                    self.toggle()
                else:
                    self.enabled = False
                    self.apply_action(action)
                return

    # --- TEST A ROUND OR ENDING.
    # clear the old dialogue before jumping to another round.
    def apply_action(self, action):
        panel = self.panel
        panel.sounds.stop(panel.game.phase)
        panel.aids.card.enabled = False
        panel.sounds.stop("hint")
        if panel.sounds.voice:
            panel.sounds.voice.stop(destroy=False)
        panel.pending = []
        panel.wait = panel.elapsed = 0
        outcomes = {"Win debate": TARGET, "Draw debate": 0, "Lose debate": -TARGET}
        if action in outcomes:
            panel.game.score = outcomes[action]
            panel.game.phase = action.split()[0].lower()
            if panel.game.phase == "win":
                record_win(panel.game.opponent)
            panel.sounds.play(panel.game.phase)
            panel.seconds = 0
            if not panel.lines:
                panel.lines = opening(panel.game)
        else:
            name = action if action in DEBATES else panel.game.opponent
            if name != panel.game.opponent and self.change_rival:
                self.change_rival(name)
            panel.game = Debate(name)
            panel.seconds = 10
            if action.startswith("Round"):
                panel.game.round_number = int(action[-1])
                panel.lines = opening(panel.game)
            else:
                panel.lines = []
                panel.pending = opening(panel.game)
                panel.say_next()
        panel.update_meter()
        panel.refresh_lines()
