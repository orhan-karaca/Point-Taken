# --- DEBATE SETUP.
MOTION = "Should students be allowed to use AI for schoolwork?"
CONTEXT = ("It's 10 p.m. Your essay is due tomorrow. You've got an outline in one tab and an AI chatbot in the other.",)

# --- ROUND FORMAT.
# each round has a question, an argument, a fallacy, an explanation, four replies and feedback. no fallacy means you can pass. the best reply has no rebuttal.
ROUNDS = [
    # --- ROUND 1 - ESSAY FEEDBACK.
    (
        "Macy, what if AI only asks questions about an outline and the student writes the essay?",
        "You're saying I could hand in an essay the bot wrote and get full credit. What would that grade mean?",
        "Straw man",
        "The student would still write the essay. Macy is arguing against letting AI write it for them.",
        [
            ("Most of our class voted to allow AI feedback. That settles whether it's fair.",
             "Appeal to popularity. A vote tells me what we want. What makes the rule fair?"),
            ("My first A came right after I tried AI feedback. That's what got me the A.",
             "False cause. What else changed between that essay and the one before it?"),
            ("The bot asks what backs up my claim. I find the evidence and write the essay.", None),
            ("If you've ever used AI on an essay, you can't call it unfair when I do.",
             "Tu quoque. Even if we both did it, we'd still have to decide whether it was fair."),
        ],
        "Your example leaves both the research and the writing to the student.",
    ),
    # --- ROUND 2 - ALGEBRA PRACTICE.
    (
        "How useful is AI when a student gets stuck on an algebra problem?",
        "I followed the bot's solution last night. On today's quiz I couldn't even start a similar problem.",
        None,
        "A student can follow each step of a solution and still struggle to choose the first step alone.",
        [
            ("I'd try it first, ask for one hint if I'm stuck, then do the next one alone.", None),
            ("At midnight, I can take the full solution from AI or hand in a blank page.",
             "False dilemma. Even at midnight, you could ask for a hint and try the next step yourself."),
            ("Nobody's proved that reading the solution hurt your score. It did no harm.",
             "Appeal to ignorance. We don't know how I'd have done if I'd worked it out myself."),
            ("My study partner and I learned faster with AI. Our whole class would too.",
             "Hasty generalization. You two study together. What about the kids who learn differently?"),
        ],
        "A second problem would test whether you can apply the method on your own.",
    ),
    # --- ROUND 3 - COPYING ANSWERS.
    (
        "Suppose the school allows hints only. How closely would students follow that rule?",
        "My study group tried that. Three of us copied whole answers. I bet most students here would too.",
        "Hasty generalization",
        "Macy has evidence of copying in one study group. That group may be very different from the rest of the school.",
        [
            ("My friends stick to hints. I'm pretty sure most students would follow the rule.",
             "Hasty generalization. Why would your friends represent the school any better than mine?"),
            ("What about the kids who copy answers from the back of the textbook?",
             "Whataboutism. That's a problem too. How would a rule about hints stop students copying from AI?"),
            ("Nobody caught the rest of the class copying. They must have stuck to hints.",
             "Appeal to ignorance. Nobody caught my group either. We still copied."),
            ("Ask students in every grade how they use AI. Let them answer anonymously.", None),
        ],
        "A schoolwide survey would reach beyond one group. Anonymity could make it easier to admit copying.",
    ),
    # --- ROUND 4 - SUBSCRIPTION COSTS.
    (
        "If a teacher requires AI for a lesson, how should the school handle the cost?",
        "The school has to buy everyone a subscription. Otherwise, the only fair thing is to drop the lesson.",
        "False dilemma",
        "Equal access matters. Macy overlooks the possibility of designing the lesson around free features.",
        [
            ("We leave the cost of private tutors to families. Why treat AI differently?",
             "False analogy. I can finish my homework without hiring a tutor. Here the teacher requires AI."),
            ("Run the lesson on school computers using the same free version for everyone.", None),
            ("Most parents say it's fair to let families choose their own plan. That settles it.",
             "Appeal to popularity. How does a majority vote help the kid whose family can't pay?"),
            ("You can afford the paid version, Macy. Why take your view on fairness seriously?",
             "Ad hominem. How does my family's budget change what another family can afford?"),
        ],
        "Your plan gives everyone the same tools during class without requiring a family to pay.",
    ),
    # --- ROUND 5 - CHECKING FACTS.
    (
        "What concern would remain if every student had the same access?",
        "I keep mixing up the dates of two battles. If the bot swaps them too, I'll be studying the wrong answer.",
        None,
        "Macy explains why students who need help with a topic may also struggle to spot errors in the answer.",
        [
            ("It got every date on my last quiz right. We can trust it for the whole course.",
             "Hasty generalization. How much of the entire course did that one quiz cover?"),
            ("Our teacher mixed up those dates last week. Why aren't we talking about that?",
             "Whataboutism. I'd want that fixed too. How do I catch the bot's mistake when I'm studying alone?"),
            ("Let AI quiz us. Check each answer against the timeline in our textbook.", None),
            ("My brother builds chatbots. If he says those dates are right, I believe him.",
             "False authority. I'd ask him about the code. What makes him an expert on history?"),
        ],
        "The textbook gives students an independent way to check the dates before they memorize them.",
    ),
]
