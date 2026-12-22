# Point Taken

[Watch the Point Taken demo](https://youtu.be/w-wck4tHEDs)

## Running Point Taken

On Windows, install 64-bit Python 3.13 if you don’t already have it. The launcher requires Python 3.12 or newer. This version was tested with Python 3.13.

1. Right-click the downloaded ZIP and choose Extract All.
2. Open the extracted folder, find Point Taken Game.cmd and double-click it. Keep the other files and folders beside it.

## FAQ

### What is Point Taken?

Point Taken is an interactive debate game for high school students interested in debate, philosophy and critical thinking. You practise spotting logical fallacies, or mistakes in reasoning, and choosing strong arguments of your own.

### Who do I debate first?

Choose Macy from the main menu. Each win unlocks the next opponent.

- Macy asks whether students should be allowed to use AI for schoolwork.
- Beat Macy to face Theo and debate whether everyone in a group should get the same grade.
- Beat Theo to face Chase and debate whether schools should punish students for what they post after school.

### How does a round work?

Each debate lasts up to five rounds. The moderator introduces the topic and asks a question. Read your opponent’s answer in the side panel. You can use the mouse wheel or drag the scrollbar to reread the current exchange.

Once your opponent finishes, you have 10 seconds to choose Objection! or Let it stand. After the moderator’s ruling, click Your turn and choose the strongest of four replies. The moderator explains a strong reply, or your opponent challenges a weak one. Click Next round to continue if the debate is still going.

### When should I object?

Object when you can point out a mistake in the reasoning. For example, suppose someone argues that school should start later because most students want it to. A popular idea isn’t necessarily a good one. Relying on popularity alone is an appeal to popularity. If the reasoning holds up, choose Let it stand even if you disagree with the conclusion.

Clicking Objection! gives you a fresh 10 seconds to type the fallacy’s name. Use Backspace to edit, then press Enter or click Submit objection. Spaces and capitalization don’t matter. If the game doesn’t recognize the name, you can try again while the clock keeps running. A recognized but incorrect answer costs a point.

The Fallacy library in the main menu explains all 19 fallacies and lists accepted alternative names.

### How do I use the lifelines?

Drag a lifeline’s gold handle to the left and release it. You can use each lifeline once per debate. The three lifelines are inspired by *Who Wants to Be a Millionaire?*

- 50/50 removes two weaker replies when you’re choosing your argument.
- Slow time makes the clock run at half speed while you decide whether to object. The typing timer runs at normal speed.
- Hint pauses the game and gives you a clue while you judge an argument, name a fallacy or choose a reply. Click × to resume.

### How does crowd favor work?

The bar on the left starts at zero. Green means you’re ahead and red means your opponent is ahead.

- Gain 1 point for correctly naming a fallacy or choosing the strongest reply.
- Lose 1 point for a wrong objection, missing a fallacy, running out of time on either clock or choosing a weaker reply.
- Letting a sound argument stand leaves the score unchanged.

### How do I win, lose or draw?

Reaching +5 wins the debate immediately. Reaching −5 ends it in a loss. Otherwise, the score after your final reply in round five decides the result. A positive score wins, a negative score loses and zero is a draw.

### What happens after a debate?

Choose Play again to restart against the same opponent or Main menu to see who’s unlocked. A loss or draw never takes an unlock away. The game saves the furthest opponent you’ve unlocked in `saves/progress.txt` after your first unlock. It doesn’t save unfinished rounds. To start over with only Macy, close the game and rename that file.

### How do I access the admin panel?

Press F1 during a debate to pause the game and open the admin panel. Press F1 again to close it. The panel shows whether to object, which fallacy to name and which reply is strongest.

For testing, you can switch opponents, jump to any round, restart the debate or force a win, loss or draw. Forcing a win can unlock the next opponent and save that progress.

## Project Files and Folders

### main_menu

- menu.py: draws the debate selection screen, grays out locked opponents, handles clicks, displays the FAQ and fallacy library.

### dialogue

- macy_lines.py, theo_lines.py and chase_lines.py: contain each opponent’s questions, arguments, rulings, reply choices and feedback.
- hints.py: stores two hints per round, one for judging the argument and one for choosing a reply.

### gameplay

- debate.py: tracks rounds and scores, checks objections, grades replies, tracks lifelines, decides the winner.
- fallacies.py: lists fallacy definitions and accepted names.
- progress.py: saves and loads unlocked opponents.
- sounds.py: plays voices and sound effects, checks clip lengths to time the dialogue.

### panel

- panel.py: updates the debate panel, runs the countdown, tracks crowd favor, sends choices to debate.py.
- buttons.py: draws the action buttons, reply choices and countdown.
- transcript.py: arranges the opening lines, wraps the dialogue, matches portraits to speakers.
- aids.py: handles the lifeline sliders, displays hints.
- admin.py: opens the testing panel with F1 during a debate, shows answers, switches opponents and rounds, and tests endings. Forcing a win can save an unlock.

### models

- room.py: builds the hall, places the desks, speakers, benches and audience.
- parts.py: builds shared features like faces, hair and uniforms.
- macy_model.py, theo_model.py, chase_model.py, player_model.py and moderator_model.py: give each character a distinct look.
- audience_model.py: creates four types of seated students.
- bench_model.py: builds the audience benches.

### assets

- portraits: holds the characters’ expressions.
- sfx: holds voices, objections, lifeline sounds, score changes and ending sounds.
- objection_mini_clock.png: shows the clock beside the countdown.

## Project reflection

### Lessons Learned

**Resetting lifelines**

Resetting everything between rounds would let players reuse lifelines. Resetting nothing would leave answers hidden in the next round. The game keeps spent lifelines and eliminated answers in separate sets and clears only the eliminated answers between rounds. The key was deciding how long each piece of information needed to last.

**Removing two wrong answers**

Picking a random answer twice could remove the same answer both times. The game collects the positions of the incorrect answers in a list and uses Python’s `random.sample()` to pick two unique positions. This avoids having to write a loop to check for duplicates and try again.

**Preventing repeating sound effects**

The moderator’s voice kept restarting as the game updated. Moving the sound trigger to the point where a new line of dialogue appears solved the problem. The screen needs to update continuously, but the sound only needs to start once per line.

**Checking typed answers**

Differences in spacing and capitalization could cause a correct answer to be marked wrong. The game converts both answers to lowercase and removes spaces before comparing them. A dictionary groups alternative names for the same fallacy. Handling those differences in one place keeps the scoring rules simple.

**Preventing duplicate scoring**

A double-click or a submission just as the timer ran out could cause the score to change twice. The game checks the current debate phase before accepting an action and changes phases as soon as it awards points. That makes a second click or a late timeout harmless.

**Determining when the debate ends**

Checking the score as soon as the last round begins could end a close debate before the player gets a final reply. The game checks for a five-point lead after every score change, but otherwise waits until the final reply has been scored. When a condition is checked matters just as much as what it checks.

**Matching round numbers to questions**

Round one corresponds to position zero in a Python list, so the game subtracts one from the round number. If the round number ever reached zero, that calculation would give -1, which Python treats as the last item in the list. Checking the round number first catches a mistake that could otherwise load the wrong question without crashing the game.

### Opportunities

**Improved graphics and character models**

The game already serves its purpose, but I’d like to give the characters more personality. The current models are built from simple 3D shapes in Ursina. Next time, I’d use Blender to make more detailed models and animate them before bringing them into Ursina. I’d add small movements like breathing while listening, along with reactions to winning or losing a point. I’d also add short cutscenes to introduce each opponent.

**Player vs. player**

I’d add a mode where two friends could debate each other. Having to listen to a friend’s argument, spot a fallacy and explain the objection on the spot would make the game feel closer to a real debate. I think it would be especially fun to see how a friend responds when you challenge their reasoning.

**New debate rooms**

All three debates currently take place in the same room. I’d start Macy’s debate in a classroom, move Theo’s to a school auditorium and bring back the blue championship hall for Chase. Each room would get bigger and more detailed as the player progresses, so the final debate would feel like an event.

### Wins

My main goal was to make the game work well from start to finish. I’m most proud of how the debate logic and the side panel work together. The panel was the hardest part to get right because it’s where the player follows the conversation and makes decisions. The scrolling chat history was especially tricky. Players can scroll back to check exactly what their opponent said while the debate topic and their choices stay in view.

I’m also proud that all three lifelines work alongside the timer and scoring system. Players can use 50/50 to narrow four replies down to two, slow the clock when they need more time to decide whether to object, or pause for a hint. Each lifeline can only be used once per debate, so players have to decide when it’s worth using one.

The character models are simple, but I think the portraits and expressions give each opponent enough personality to keep the debate immersive. The sound design is one of my favourite parts of the game. Each character has a distinct voice that plays when their message appears, and I like that players can hear whether they gained or lost a point without taking their eyes off the conversation.

## Development and credits

### Game engine and graphics libraries

The Windows launcher installs the three direct dependencies listed in requirements.txt along with their dependencies. The version numbers below match the project’s installed versions.

- Ursina 8.3.0 runs the game. main.py creates the window, sets the camera angle and swaps opponents. In models, parts.py builds the characters from shapes, room.py builds the hall, and audience_model.py and bench_model.py build the seating area. parts.py, room.py and bench_model.py use the unlit shader for flat colours. gameplay/sounds.py uses Audio to play clips and read their lengths.
- Panda3D 1.10.16 powers Ursina’s 3D rendering. The game also imports loadPrcFileData directly in main.py to request four-sample anti-aliasing for smoother model edges on supported hardware.
- Pillow 13.0.0 is imported as PIL. It draws the menu in main_menu/menu.py and the interface in panel. Image and ImageDraw create the screens, text and shapes. ImageFont loads fonts in transcript.py, ImageOps colours the button gradients in buttons.py, and ImageChops adds grain to the background in panel.py.

The menu, debate panel, admin panel and lifelines use Ursina’s Entity and Texture to display the images drawn by Pillow. In panel/panel.py, mouse handles clicks and dragging, and time.dt measures the time between frames for the countdown and dialogue.

### Python standard library

- pathlib.Path locates the assets folder in main.py, the progress file in gameplay/progress.py, the audio clips in gameplay/sounds.py, the clock icon in panel/buttons.py and the portraits in panel/transcript.py.
- random.sample picks two different wrong answers in gameplay/debate.py. random.Random uses a fixed seed in panel/panel.py so the background grain stays the same.
- math.cos, math.sin and math.tau position the curls around Theo’s head in models/theo_model.py.

### Imports within the project

- main.py loads the room, opponent models and menu. The character model files import shared shapes and clothing from models/parts.py.
- main_menu/menu.py uses the debate list, saved progress and fallacy definitions to build the menu. It opens the debate panel when an opponent is selected.
- gameplay/debate.py imports the three opponents’ scripts from dialogue and accepted fallacy names from gameplay/fallacies.py.
- panel/panel.py connects the debate rules, saved progress and sounds to the buttons, transcript, lifelines and admin panel. panel/aids.py gets clues from dialogue/hints.py.

### Sources

“Accessing Config Vars in a Program.” *Panda3D Manual*, version 1.10, [docs.panda3d.org/1.10/python/programming/configuration/accessing-config-vars-in-a-program](https://docs.panda3d.org/1.10/python/programming/configuration/accessing-config-vars-in-a-program).

“Antialiasing.” *Panda3D Manual*, version 1.10, [docs.panda3d.org/1.10/python/programming/render-attributes/antialiasing](https://docs.panda3d.org/1.10/python/programming/render-attributes/antialiasing).

“Documentation.” *Ursina Engine*, [www.ursinaengine.org/documentation.html](https://www.ursinaengine.org/documentation.html).

“Handbook.” *Pillow (PIL Fork) Documentation*, version 13.0.0, [pillow.readthedocs.io/en/stable/handbook/index.html](https://pillow.readthedocs.io/en/stable/handbook/index.html).

Soni, Sachin. “Basics of Pillow Library in Python.” *Medium*, 12 May 2023, [medium.com/@sachinsoni600517/basics-of-pillow-library-in-python-74aaca4f8825](https://medium.com/@sachinsoni600517/basics-of-pillow-library-in-python-74aaca4f8825).

### SFX

- [gasp.wav — Iconic audience gasp sound effect](https://www.youtube.com/watch?v=SP6T_RjPBZg)
- [hint.wav — Who Wants to Be a Millionaire? — Phone-a-Friend](https://www.youtube.com/watch?v=wLjhHF8sxic)
- [half.wav — Who Wants to Be a Millionaire? — 50/50](https://www.youtube.com/watch?v=wLjhHF8sxic)
- [macy.wav — Speaking – Animal Crossing Sound Effect](https://www.youtube.com/watch?v=qfSJjC8a4GQ)
- [theo.wav — Theo and Madeline’s Campfire Conversation – Celeste](https://www.youtube.com/watch?v=3ZnwoeGDlrA)
- [chase.wav — Dialogue blip from Ace Attorney](https://www.youtube.com/watch?v=KG4Y27IeSV4)
- [moderator.wav — Sans voice from Undertale](https://www.youtube.com/watch?v=gGROjaIw5Xw)
- [objection.wav — Metal Gear Solid alert](https://www.youtube.com/watch?v=29ayN0ExAFw)
- [favor_up.wav — Persona 5 music note effect](https://www.youtube.com/watch?v=thwsv3LU4Ys)
- [favor_down.wav — Undertale damage effect](https://www.youtube.com/watch?v=HDjm4-SL6p8)
- [slow.wav — Slow Motion Sound Effect](https://www.youtube.com/watch?v=z_epWpdsHJc)
- [win.wav — YAY Kids celebration](https://www.youtube.com/watch?v=3a0pqvHnsGQ)
- [lose.wav — The Price Is Right losing horn](https://www.youtube.com/watch?v=_asNhzXq72w)
- [player.wav](assets/sfx/player.wav)
- [draw.wav](assets/sfx/draw.wav)

### AI Use

The code in this project was written by me. ChatGPT was used as a support tool to improve parts of the implementation, as described below. I reviewed, tested, and edited all AI-suggested code before including it.

**Code (written by me, improved with AI help)**
- **Mouse click detection, scrollable chat history and portrait reactions** (`panel.py`): I wrote the initial implementation. ChatGPT was used to suggest improvements to [e.g. the scroll offset logic and click boundary checks].
- **Admin panel for playtesting and debugging** (`panel/admin`): I designed and wrote the panel. ChatGPT was used to help [e.g. debug input handling and simplify the code].
- **Round Logic: moving between rounds and keeping track of current round** (`debate.py`): I wrote the initial implementation, ChatGPT was used to make further improvements.
- **Menu: showing topic beside portrait, locked debate logic** (`menu.py`): I wrote the initial implementation. ChatGPT was used to make further improvements.

**Content (generated with AI)**
- **Character portraits and reaction images** (`assets/portraits`): generated using ChatGPT.
- **Character dialogue** (`dialogue/`): generated using ChatGPT [and edited by me].
