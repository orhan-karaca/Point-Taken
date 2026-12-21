# --- DEBATE SETUP.
MOTION = "Should everyone in a group get the same grade?"
CONTEXT = ("Four students hand in one report. It earns an 88. One student says she did half the work.",)

# --- ROUND FORMAT.
# each round has a question, an argument, a fallacy, an explanation, four replies and feedback. no fallacy means you can pass. the best reply has no rebuttal.
ROUNDS = [
    # --- ROUND 1 - TEAM RESULTS.
    (
        "Theo, how would one grade for a group report show what each student learned?",
        "Our goalie and I share the win even if I only play ten minutes. A group grade should work the same way.",
        "False analogy",
        "A win tells us how the team did. It can't tell us how well each player played.",
        [
            ("So you think an hour of research takes as much effort as a week of it?",
             "Straw man. I said we should share the grade. One of us might have worked longer."),
            ("Give us one mark for the report and another for how we each explain a source.", None),
            ("My last two groups left me with all the writing. Most groups work like that.",
             "Hasty generalization. How much can two groups tell you about the rest of the school?"),
            ("We should get separate marks because that's how history class has always worked.",
             "Appeal to tradition. What makes that fair besides the fact we're used to it?"),
        ],
        "The group gets credit for the report. Each student also has to show how they used the evidence.",
    ),
    # --- ROUND 2 - HELPING CLASSMATES.
    (
        "Your section's done, but a classmate is stuck. Would sharing a grade change what you do next?",
        "If your section still needs evidence, I'll help you find it. With one grade, your section affects me too.",
        None,
        "Theo's mark still depends on the whole report. That gives him a reason to help after his part is done.",
        [
            ("Help once and they'll start relying on you. Soon you'll be writing it all.",
             "Slippery slope. How does helping you find a source turn into writing the whole report?"),
            ("Either we each earn our own grade or nobody has to do their share.",
             "False dilemma. We could share a mark and still have to show our own research notes."),
            ("You're always asking for extensions. Why take your advice about teamwork?",
             "Ad hominem. My deadlines have nothing to do with why I'd help a classmate."),
            ("Keep part of the mark shared. Give individual credit for helping with research.", None),
        ],
        "Theo still benefits when the report improves, and he can earn credit for helping his partner.",
    ),
    # --- ROUND 3 - GROUP MEETINGS.
    (
        "What if the teacher sat in on a group meeting to see what each student contributes?",
        "Why should I lose marks for staying quiet when I'm the one keeping track of our sources?",
        "Loaded question",
        "Theo assumes the teacher would penalize him for being quiet. Nobody proposed grading how often he speaks.",
        [
            ("I'd check your notes and ask which source changed what we wrote.", None),
            ("In my last group, the hardest workers spoke the most. I'd use that rule here.",
             "Hasty generalization. Why assume the quietest person does the least work in every group?"),
            ("Nobody heard you suggest a source, so we know you didn't find any.",
             "Appeal to ignorance. I could've put three links in the group chat before we met."),
            ("I'd feel awful getting the same mark after leading every meeting. I deserve more.",
             "Appeal to emotion. I get why you'd be upset. How do we compare your work with mine?"),
        ],
        "Theo can point to a change his research made, even if he barely spoke in the meeting.",
    ),
    # --- ROUND 4 - WORK BEHIND THE SCENES.
    (
        "What might the teacher miss when reading the final draft?",
        "Maya's section cites a survey. I spent lunch tracking down the original study, but only her name's on it.",
        None,
        "The citation tells the teacher where the numbers came from. It doesn't say who tracked down the study.",
        [
            ("What about the kids who copied whole paragraphs off the internet?",
             "Whataboutism. That's worth checking too. How would the teacher know I helped Maya?"),
            ("You and Maya could show an earlier draft and explain how you found the study.", None),
            ("So you think there's no way to tell who did the research on a group report?",
             "Straw man. I said you couldn't tell from the final draft. You could always ask Maya."),
            ("If most of the group thinks Maya found the study, I'd count that as proof.",
             "Appeal to popularity. Everyone could make the same guess after seeing her name on it."),
        ],
        "Comparing drafts shows when the source changed. Theo and Maya can explain who found it and who used it.",
    ),
    # --- ROUND 5 - FAIR WORKLOAD.
    (
        "Before handing out grades, how did your teacher check whether the workload was fair?",
        "She asked us at our table if anyone was doing too much. Nobody complained, so everyone did their share.",
        "Appeal to ignorance",
        "We still don't know who did what. It's hard to say you covered for a friend who's sitting next to you.",
        [
            ("My group argued over every task. Sharing a grade always leads to fights.",
             "Hasty generalization. Why expect every group to fight just because yours did?"),
            ("I bet someone in your group got away with doing nothing. Can you prove me wrong?",
             "Shifting the burden of proof. You're saying someone did nothing. What makes you think so?"),
            ("My group stopped arguing when we got separate marks. The new rule fixed it.",
             "False cause. Did anything else change, like who was in your group?"),
            ("Ask each person privately what they did and whether they covered for anyone.", None),
        ],
        "In private, Maya could give Theo credit for the study or say if she had to cover for someone.",
    ),
]
