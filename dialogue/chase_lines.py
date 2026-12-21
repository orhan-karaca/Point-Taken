# --- DEBATE SETUP.
MOTION = "Should schools punish you for what you post after school?"
CONTEXT = (
    "Eli and Liv are in the school band. On Saturday, Eli posted a clip of Liv hitting a wrong note.",
    "On Monday, classmates played the clip out loud on their phones during Liv's solo in music class.",
)

# --- OPENING CHALLENGE.
CHASE_LINE = "You've beaten everyone else. Let's see what you've learned."

# --- ROUND FORMAT.
# each round has a question, an argument, a fallacy, an explanation, four replies and feedback. no fallacy means you can pass. the best reply has no rebuttal.
ROUNDS = [
    # --- ROUND 1 - THE INTERRUPTED SOLO.
    (
        "Chase, should Eli get detention for a post he made at home?",
        "I think so. Liv had to start over twice. Eli posted it at home, but it cost her time in class.",
        None,
        "Chase shows how the post disrupted rehearsal. We still have to decide who should face a penalty.",
        [
            ("My friends post clips of me messing up. Most of us can laugh it off.",
             "Hasty generalization. You know how you feel about it. Have you asked Liv?"),
            ("So now the principal gets to approve everything we post?",
             "Straw man. I brought up one post that disrupted rehearsal. Who said anything about approving posts?"),
            ("We replay mistakes in band to improve. Eli's clip is just a practice tape.",
             "False analogy. We listen back after a take. They played it over Liv while she was trying to finish."),
            ("I'd give the kids who played it detention. Eli's parents can handle the post.", None),
        ],
        "You draw a clear line. The school handles what happened in class and the family deals with the post.",
    ),
    # --- ROUND 2 - THE DETENTION WARNING.
    (
        "The principal warned Eli he could get detention. Did that help?",
        "The clip was up all weekend. Ten minutes after that warning, it was gone. That's what got Eli to delete it.",
        "False cause",
        "The timing fits. We still don't know who took the clip down or why.",
        [
            ("You got detention twice last week. Why take your word on what works?",
             "Ad hominem. What do my detentions have to do with why Eli's clip came down?"),
            ("Did Eli delete it, or did the app take it down after someone reported it?", None),
            ("Why is the principal taking credit for getting the clip removed?",
             "Loaded question. Did the principal ever take credit?"),
            ("Nobody's proved detention works. We know it wouldn't help here.",
             "Appeal to ignorance. How does a lack of proof tell you it would fail?"),
        ],
        "A notice from the app could tell us whether it removed the clip. That's something we can check.",
    ),
    # --- ROUND 3 - SHARING THE CLIP.
    (
        "Ten students forwarded the clip. Should all ten get the same penalty?",
        "I asked two of them why they sent it. Both wanted to embarrass Liv. I think that's what all ten had in mind.",
        "Hasty generalization",
        "Two students told Chase what they meant to do. The other eight may have had different reasons.",
        [
            ("What if someone sent it to warn Liv? I'd check who got each message.", None),
            ("Most of the band voted against detention. That's the fair call.",
             "Appeal to popularity. A vote tells us what the band wants. How does it tell us what's fair?"),
            ("You've forwarded clips like that too, Chase. You can't call them out.",
             "Tu quoque. If I did it too, would that make it okay for them?"),
            ("Either all ten get a pass or the principal is playing favorites.",
             "False dilemma. What if the principal finds out they did different things?"),
        ],
        "A warning to Liv and a joke at her expense could both show up as a forward. The messages matter.",
    ),
    # --- ROUND 4 - THE MESSAGE.
    (
        "Eli sent the group a message saying, 'Play it when she starts.' What does that change?",
        "He set it up. If the kids who hit play get detention, why should Eli get a pass just because he was home?",
        None,
        "Eli asked them to interrupt the solo. Chase has a reason to hold him responsible for what happened in class.",
        [
            ("You want to give Eli detention without hearing his side. That's unfair.",
             "Straw man. I'd hear him out. I said he helped plan it."),
            ("What about the kids who sat there laughing? Nobody's talking about them.",
             "Whataboutism. We can talk to them too. What should happen to the kid who set it up?"),
            ("He set it up. I'd ask him to tell the group to stop and delete their copies.", None),
            ("First it's one post. Then it's private chats. Soon they'll check our phones.",
             "Slippery slope. How do we get from one message to teachers checking everyone's phone?"),
        ],
        "You give Eli a way to undo some of the harm by reaching the same people he encouraged.",
    ),
    # --- ROUND 5 - THE CONCERT.
    (
        "Chase, you want Eli to sit out Friday's concert. What's your question for your opponent?",
        "Why is keeping Eli in the concert more important to you than letting Liv finish her solo?",
        "Loaded question",
        "The question assumes you care more about Eli's spot than Liv's solo. You haven't said that.",
        [
            ("We've always let everyone who rehearsed play in the concert. Stick to that.",
             "Appeal to tradition. Why does the usual rule make sense after what happened to Liv?"),
            ("It isn't. Collect phones before we go onstage. They can both play.", None),
            ("Our best trumpet player says Eli should play. She knows music better than us.",
             "False authority. I'd ask her about the music. What makes her the expert on discipline?"),
            ("If you could see how excited Eli's little brother is, you'd let him play.",
             "Appeal to emotion. I'd hate to disappoint him. How does that settle what's fair to Liv?"),
        ],
        "You challenge the assumption and give the director a way to prevent another interruption.",
    ),
]
