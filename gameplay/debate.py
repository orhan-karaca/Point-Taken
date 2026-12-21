from random import sample

from dialogue import chase_lines, macy_lines, theo_lines
from .fallacies import FALLACIES


# --- DEBATE FILES.
# each name points to that opponent’s script.
DEBATES = {"Macy": macy_lines, "Theo": theo_lines, "Chase": chase_lines}
TARGET = 5

# each lifeline lists the phases when the player can use it.
AID_PHASES = {"half": ("reply",), "slow": ("listen",), "hint": ("listen", "type", "reply")}


# --- FALLACY NAMES.
# normalizing answers. ignore spaces and capital letters so “strawman” and “straw man” match.
def normalize(name):
    return "".join(name.lower().split())


# names separated by a slash share one entry in the fallacy library.
NAMES = {}
for heading, definition in FALLACIES:
    for name in heading.split(" / "):
        NAMES[normalize(name)] = heading


class Debate:
    # --- STARTING A DEBATE.
    def __init__(self, opponent="Macy"):
        # load the opponent’s questions and start round one with zero crowd favor.
        self.opponent = opponent.title()
        self.script = DEBATES[self.opponent]
        self.round_number = 1
        self.score = 0
        self.phase = "listen"

        # start with an empty answer box and all three lifelines available.
        self.entry = ""
        self.retry = False
        self.used = set()
        self.eliminated = set()
        self.slow = False

    # --- PLAYER AIDS.
    # check if the lifeline is unused and allowed during the current phase.
    def can_use(self, key):
        return key not in self.used and self.phase in AID_PHASES.get(key, ())

    def use_aid(self, key):
        if not self.can_use(key):
            return False

        # find the wrong replies and randomly remove two of them.
        if key == "half":
            replies = self.current_round[4]
            wrong = [i for i, (_, rebuttal) in enumerate(replies) if rebuttal]
            self.eliminated = set(sample(wrong, 2))

        # tell the countdown to run at half speed.
        elif key == "slow":
            self.slow = True

        # each lifeline can only be used once per debate.
        self.used.add(key)
        return True

    # --- SCORING.
    def award(self, points, phase):
        # clear the retry message and turn off slow time.
        self.retry = False
        self.slow = False

        # update crowd favor and move to the next phase.
        self.score += points
        self.phase = phase

        # end the debate when either side leads by five or the last reply is scored.
        if abs(self.score) >= TARGET or (phase == "result" and self.round_number == len(self.script.ROUNDS)):
            # zero is a draw. a positive score wins and a negative score loses.
            if self.score == 0:
                self.phase = "draw"
            else:
                self.phase = "win" if self.score > 0 else "lose"

    # --- MOVING BETWEEN ROUNDS.
    # return the lines the panel should show next. an empty list means nobody speaks.
    def decide(self, choice):
        # playing again resets the score and lifelines but keeps the same opponent.
        if self.phase in ("win", "lose", "draw"):
            if choice == "restart":
                self.__init__(self.opponent)
            return []

        # clear the typed answer and show all four new replies. keep the score and any spent lifelines.
        if self.phase == "result" and choice == "next":
            self.round_number += 1
            self.eliminated.clear()
            self.entry = ""
            self.phase = "listen"
            return []

        # after the ruling, let the player choose a reply.
        if self.phase == "ruling" and choice == "replies":
            self.phase = "reply"
            return []

        # --- CHOOSING A REPLY.
        if self.phase == "reply" and choice in ("reply0", "reply1", "reply2", "reply3"):
            # the last digit identifies the reply. ignore choices hidden by 50/50.
            index = int(choice[-1])
            if index in self.eliminated:
                return []

            # a reply with a rebuttal loses a point. the strongest reply earns one.
            replies, praise = self.current_round[4:]
            argument, rebuttal = replies[index]
            if rebuttal:
                self.award(-1, "result")
                feedback = (self.opponent, f"Objection! {rebuttal}")
            else:
                self.award(1, "result")
                feedback = ("Moderator", praise)
            return [("You", argument), feedback]

        # --- OBJECTING OR PASSING.
        # slow time ends when the player objects. the typing timer runs at normal speed.
        if self.phase == "listen" and choice == "object":
            self.slow = False
            self.phase = "type"
            return [("You", "Objection!")]

        # if the script gives no fallacy name, the argument is sound.
        answer, explanation = self.current_round[2:4]
        verdict = answer or "Sound argument"

        # running out of time costs one point on either timer.
        if self.phase in ("listen", "type") and choice == "timeout":
            self.award(-1, "ruling")
            return [("Moderator", f"Time’s up! {verdict}. {explanation}")]

        # passing only costs a point if the player missed a fallacy.
        if self.phase == "listen" and choice == "stand":
            line = "Let it stand."
            points = -1 if answer else 0
        elif self.phase == "type" and choice == "submit" and self.entry.strip():
            line = self.entry.strip()
            guess = NAMES.get(normalize(line))

            # let the player retry an unknown name while the clock keeps running.
            if not guess:
                self.retry = True
                self.entry = ""
                return []

            # accept any name listed under the same fallacy. a wrong objection costs a point.
            correct = answer and guess == NAMES[normalize(answer)]
            points = 1 if correct else -1
        else:
            return []

        # apply the score once, then show the player’s line and the moderator’s explanation.
        self.award(points, "ruling")
        return [("You", line), ("Moderator", f"{verdict}. {explanation}")]

    # --- CURRENT ROUND.
    # check the round exists before subtracting one. otherwise round zero would load the last round.
    @property
    def current_round(self):
        if not 1 <= self.round_number <= len(self.script.ROUNDS):
            raise ValueError("Round number out of range")
        return self.script.ROUNDS[self.round_number - 1]
