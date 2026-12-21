# --- HINT PAIRS.
# the first hint helps with the objection. the second helps with the reply.
HINTS = {
    # --- MACY.
    "Macy": [
        ("Who writes the essay in each version of the plan?",
         "If AI asks a question, what work is still yours to do?"),
        ("What did Macy have to figure out for herself on the quiz?",
         "How could you tell if you learned to solve that kind of problem?"),
        ("What does Macy know about the rest of the school?",
         "What would make it easier to get honest answers about copying?"),
        ("Is there a fair way to use AI that Macy hasn't considered?",
         "Could you still take part in the lesson if you couldn't pay?"),
        ("Would Macy notice if the bot made the same mistake she does?",
         "What would you check before memorizing those dates?"),
    ],
    # --- THEO.
    "Theo": [
        ("Does a grade tell you the same thing as the score in a game?",
         "What if your group did great work but you learned very little?"),
        ("Whose work can still affect Theo's grade once he's done?",
         "If grades differ, why would you still help a teammate?"),
        ("What has Theo assumed about how the teacher gives marks?",
         "What could a quiet student show you after the meeting?"),
        ("Does Maya's name on the page tell you who found the study?",
         "How could Theo show what he did to help Maya?"),
        ("Why might someone with an unfair workload keep quiet?",
         "When would you feel free to say a friend did too little?"),
    ],
    # --- CHASE.
    "Chase": [
        ("What changed for Liv when the clip reached rehearsal?",
         "Which part of this could a teacher have stopped in class?"),
        ("Does the timing tell you why the clip disappeared?",
         "What else could explain why the clip came down?"),
        ("How many students told Chase why they shared it?",
         "What would help you tell why someone sent the clip?"),
        ("What does the message tell you about Eli's role?",
         "How could Eli use his influence to help Liv now?"),
        ("What does Chase assume you care about most?",
         "What could keep Liv's solo from being interrupted again?"),
    ],
}


# --- CHOOSING A HINT.
# round one uses the first pair at index zero.
def text(game):
    challenge, reply = HINTS[game.opponent][game.round_number - 1]
    if game.phase in ("listen", "type"):
        return challenge
    if game.phase == "reply":
        return reply
    return ""
